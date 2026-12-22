# Ucb102 · 双通道同步 IEPE 采集卡

[![MIT](https://img.shields.io/badge/license-MIT-126b56)](LICENSE)
[![Rev.A P15](https://img.shields.io/badge/hardware-Rev.A%20P15-234770)](hardware/Ucb102_RevA/)
![双通道](https://img.shields.io/badge/IEPE-2%20channels-965312)
[![工程校验](https://github.com/wangjiarui007/Ucb102/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/wangjiarui007/Ucb102/actions/workflows/verify.yml)

**Rev.A P15　|　双路 24 位　|　每通道最高 200 kS/s 输出目标　|　千兆以太网**

Ucb102 面向机械振动、声学测量和双通道相位分析。两个 BNC 输入共用采样时钟，可同步记录激励与响应，或比较两个测点的振动信号。板载双路 IEPE 恒流源，为传感器提供独立激励。

[电路与选型](docs/design.md) · [原生工程](hardware/Ucb102_RevA/Ucb102_RevA.eprj3) · [物料清单](manufacturing/BOM.csv) · [制造文件](manufacturing/) · [验证数据](validation/)

| [正面 · Top](docs/images/top.png) | [背面 · Bottom](docs/images/bottom.png) |
|:---:|:---:|
| ![PCB 正面](docs/images/top.png) | ![PCB 背面](docs/images/bottom.png) |

裸板图由 P15 Gerber 和钻孔文件渲染，背面按翻板视角显示。点击标题查看大图。

## 采集性能

两种模式分别面向宽带瞬态捕获和低噪声频谱分析。下表为整机设计目标，采样率按每通道计算。ADC 采样数据经数字滤波和重采样后输出。

| 指标 | 宽带模式 | 低噪声模式 |
|---|---:|---:|
| ADC 采样率 | 384 kS/s | 96 kS/s |
| 输出采样率 | **200 kS/s** | **64 kS/s** |
| 有效通带 | 20 Hz–80 kHz | 20 Hz–20 kHz |
| 通带幅度偏差（相对 1 kHz） | ±0.5 dB | ±0.2 dB |
| 输入短接噪声（IEPE 关闭，非计权） | ≤ 50 µV RMS | ≤ 35 µV RMS |
| SINAD（1 kHz，−1 dBFS） | ≥ 85 dB | ≥ 90 dB |
| 双通道相位差（同源输入） | ≤ 2° @ 80 kHz | ≤ 0.5° @ 20 kHz |

低噪声模式的动态范围目标为 **≥ 100 dB**。双通道在 1 kHz 同源输入、校准后的增益差目标为 ≤ 0.05 dB。详见[指标与测试条件](docs/history/validation/acceptance_matrix.csv)。

## 输入与接口

| 项目 | 设计规格 |
|---|---|
| 模拟输入 | 双 BNC，交流耦合，±5 V 峰值（10 Vpp） |
| IEPE 激励 | 每通道标称 4 mA，目标顺应电压 ≥ 24 V |
| 采样链路 | TLV9164 / TLV9162 模拟调理 → TLV320ADC6140 同步采样 |
| 数据链路 | NXP i.MX RT1171 → RGMII → KSZ9031 → 1000BASE-T |
| 供电与尺寸 | 12 V 直流独立供电，100 × 100 mm，六层 PCB |

## 系统架构

```mermaid
flowchart TB
    P["12 V 输入与保护"] --> E["升压、稳压与双路 IEPE 恒流源"]
    P --> S["模拟与数字供电"]
    E --> A["CH0 · BNC"]
    E --> B["CH1 · BNC"]
    A --> C["输入保护、交流耦合与调理 CH0"]
    B --> D["输入保护、交流耦合与调理 CH1"]
    C --> ADC["TLV320ADC6140 · 双通道同步采样"]
    D --> ADC
    ADC -->|SAI| MCU["i.MX RT1171"]
    MCU -->|RGMII| PHY["KSZ9031"]
    PHY --> LAN["1000BASE-T"]
```

## 仿真与计算

以下结果来自设计阶段的独立模型，便于复核模拟前端、通道匹配与数字滤波各自对性能的影响。

| 验证项目 | 模型结果 |
|---|---|
| [模拟前端频响](docs/history/validation/R3_response.csv) | 相对 1 kHz，20 Hz 为 −0.018 dB，20 kHz 为 −0.007 dB，80 kHz 为 −0.169 dB |
| [模拟前端短接噪声](docs/history/validation/R3_noise.csv) | 20 Hz–20 kHz 为 10.97 µV RMS，20 Hz–80 kHz 为 22.25 µV RMS |
| [2,000 对通道容差仿真](docs/history/validation/R3_pair.csv) | 最大相位差在 20 kHz 为 0.28°，在 80 kHz 为 1.09° |
| [宽带重采样 FIR](docs/history/validation/R1_fir.csv) | 384 → 200 kS/s，通带峰峰纹波 0.0033 dB，阻带抑制 109.07 dB |

## 硬件工程

[下载 P15.1 源文件与制造包](https://github.com/wangjiarui007/Ucb102/archive/refs/tags/rev-a-p15.1.zip) · [布局检查图](validation/P15_inspection_overlay.png) · [自动校验记录](https://github.com/wangjiarui007/Ucb102/actions)

仓库包含 27 页可编辑原理图、PCB、制造文件和设计记录。采集固件需另行实现，可参考[数据帧与传输协议草案](docs/history/firmware_interface/network_protocol.md)。

## 打开工程

下载完整仓库或执行以下命令。使用嘉立创 EDA 专业版打开 hardware/Ucb102_RevA 下的 Ucb102_RevA.eprj3，保留同级目录。原设计使用 4.1.128。建议先复制一份再用新版编辑器转换。

    git clone https://github.com/wangjiarui007/Ucb102.git
    cd Ucb102
    python verify.py

校验脚本仅需 Python 3.9 或更新版本，核对 27 页图纸索引、PCB 与制造包散列、Gerber 压缩文件、BOM 与 CPL 位号、已保存的 DRC、DFM 记录及项目文档的本地链接。它不会启动 EDA 或重新仿真。原始 P15 工程的默认页 ID 未登记，发布副本已将两个默认页字段指向 00_系统索引。原理图与 PCB 文件保持原样。

## 制造与上电

1. 仅使用 [2026-12-16 制造包](manufacturing/) 内的 gerber.zip。按 JLC3313 六层 1.6 mm、中间 2116 核实叠层及阻抗。Via 钻孔文件是通孔文件的子集，避免重复钻孔。
2. 配套使用 [BOM_JLC.csv](manufacturing/BOM_JLC.csv) 与 [CPL_JLC.csv](manufacturing/CPL_JLC.csv)。复核底面方向、极性、BGA、通孔件和 U402 热孔。[7 种缺商城编码的器件](manufacturing/MPN_ONLY.csv)需按完整料号匹配。
3. 按原项目首件要求，先禁用 HV_RUN，限流上电。激励控制必须实现故障锁断，两次冷启动至少间隔 5 秒。旧版[上电测试计划](docs/P11_startup.md)仅供制定测试步骤时参考。
4. [严格 DRC 记录](manufacturing/drc.json)无明细错误，[DFM](validation/dfm.csv) 9 项通过。[CAM 核对](manufacturing/cam_check.json)覆盖 351 网和 1747 个焊盘端点。

## 授权

本项目的原创硬件设计、文档和校验脚本采用 [MIT 许可证](LICENSE)。第三方元件库、厂商资料及工具说明见 [NOTICE](NOTICE)。
