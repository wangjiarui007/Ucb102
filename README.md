# Ucb102 · Rev.A P15

双通道同步 IEPE 数据采集板，采用 12 V 独立供电，通过千兆以太网传输。100 × 100 mm 六层 PCB，双面装配，586 个器件。

**工程首件版本，尚无实测放行结论。** 仓库提供可编辑硬件、制造文件和设计记录，不含可运行的采集固件。噪声、动态范围、频响、同步精度与持续吞吐量仍需台架验证。

[电路与选型](docs/design.md) · [原生工程](hardware/Ucb102_RevA/Ucb102_RevA.eprj3) · [制造说明](manufacturing/README.txt) · [物料清单](manufacturing/BOM.csv) · [验证数据](validation/)

![P15 布局检查图](validation/P15_inspection_overlay.png)

## 打开工程

下载完整仓库或执行以下命令。使用嘉立创 EDA 专业版打开 hardware/Ucb102_RevA 下的 Ucb102_RevA.eprj3，保留同级目录。原设计使用 4.1.128。建议先复制一份再用新版编辑器转换。

    git clone https://github.com/wangjiarui007/Ucb102.git
    cd Ucb102
    python verify.py

校验脚本仅需 Python 3.9 或更新版本，核对 27 页图纸索引、PCB 与制造包散列、Gerber 压缩文件、BOM 与 CPL 位号及已保存的 DRC、DFM 记录。它不会启动 EDA 或重新仿真。原始 P15 工程的默认页 ID 未登记，发布副本已将两个默认页字段指向 00_系统索引。原理图与 PCB 文件保持原样。

## 首件制造与验证

1. 仅使用 [2026-12-16 制造包](manufacturing/) 内的 gerber.zip。按 JLC3313 六层 1.6 mm、中间 2116 核实叠层及阻抗。Via 钻孔文件是通孔文件的子集，避免重复钻孔。
2. 配套使用 [BOM_JLC.csv](manufacturing/BOM_JLC.csv) 与 [CPL_JLC.csv](manufacturing/CPL_JLC.csv)。复核底面方向、极性、BGA、通孔件和 U402 热孔。[7 种缺商城编码的器件](manufacturing/MPN_ONLY.csv)需按完整料号匹配。
3. 按原项目首件要求，先禁用 HV_RUN，限流上电。激励控制必须实现故障锁断，两次冷启动至少间隔 5 秒。旧版[上电测试计划](docs/P11_startup.md)仅供制定测试步骤时参考。
4. [严格 DRC 记录](manufacturing/drc.json)无明细错误，[DFM](validation/dfm.csv) 9 项通过。[CAM 核对](manufacturing/cam_check.json)覆盖 351 网和 1747 个焊盘端点。仍需实测时钟回流影响、IEPE 纹波、启动应力、热裕量和模拟性能。

## 授权

原创硬件采用 [CERN-OHL-P-2.0](LICENSES/CERN-OHL-P-2.0.txt)，原创文档采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)。署名及第三方材料范围见 [LICENSE](LICENSE)。
