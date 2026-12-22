"""Verify the frozen P15 snapshot using only the Python standard library."""
import csv
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
CAM = ROOT / "manufacturing"
EDA = ROOT / "hardware" / "Ucb102_RevA"


def check(condition, label):
    if not condition:
        raise SystemExit(f"FAIL: {label}")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


for line in (CAM / "SHA256.txt").read_text().splitlines():
    expected, name = line.split()
    check(digest(CAM / name) == expected, name)

report = json.loads((CAM / "cam_check.json").read_bytes())
check(digest(EDA / "pcb/PCB1.epcb2") == report["board_sha"], "PCB")
check(digest(CAM / "gerber.zip") == report["archive_sha"], "Gerber")
check(digest(CAM / "positions.csv") == report["positions_sha"], "positions")
with ZipFile(CAM / "gerber.zip") as archive:
    check(archive.testzip() is None, "Gerber CRC")

project = json.loads((EDA / "Ucb102_RevA.eprj3").read_bytes())
pages = list(EDA.rglob("*.esch2"))
check(len(pages) == 27 and all(p.stat().st_size for p in pages), "schematics")
sheets = project["profile"]["sheets"]
check(project["default_sheet"] == project["config"]["defaultSheet"] in sheets, "default sheet")
check(len(sheets) == 27, "sheet count")
for uid, sheet in sheets.items():
    page = EDA / "sch/Schematic1" / (sheet["title"] + ".esch2")
    headers = [json.loads(line.split("||", 1)[1].rstrip("|"))
               for line in page.read_text(encoding="utf-8").splitlines()
               if '"docType":"SCH_PAGE"' in line and '"type":"DOCHEAD"' in line]
    check([h["uuid"] for h in headers] == [uid], page.name)
bom = [ref.strip() for row in rows(CAM / "BOM_JLC.csv")
       for ref in row["Designator"].split(",")]
cpl = [row["Designator"] for row in rows(CAM / "CPL_JLC.csv")]
check(sorted(bom) == sorted(cpl) and len(set(bom)) == len(bom) == 586, "BOM/CPL")
drc = json.loads((CAM / "drc.json").read_bytes())
check(drc["strict"] and drc["details"] == [], "saved DRC")
dfm = rows(ROOT / "validation/dfm.csv")
check(len(dfm) == 9 and all(r["Status"] == "PASS" for r in dfm), "saved DFM")
print("PASS | P15 snapshot | 27 sheets | PCB + CAM hashes | 586 BOM/CPL refs | saved DRC/DFM")

# Check repository-relative Markdown links, including images and badges.
documents = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]
count = 0
for document in documents:
    for target in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8-sig")):
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        path = (document.parent / unquote(url.path)).resolve()
        check(path.is_relative_to(ROOT) and path.exists(), f"{document.name}: {target}")
        count += 1
print(f"PASS | {count} local links in {len(documents)} documents")
