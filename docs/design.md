# P15 电路与硬件选型

设计来源为 FUNCTIONAL_EQUIVALENT。下表按 P15 [装配明细](../manufacturing/BOM.csv)与[位号表](../validation/sourcing.csv)整理。图页编号对应[原理图目录](../hardware/Ucb102_RevA/sch/Schematic1/)。

| 模块 | P15 关键器件 | 设计考虑与复核重点 |
|---|---|---|
| 输入与稳压 · 01–03、15–16 | U101 TPS26600，U201–203 LMR36520，U301 TPS7A2450，U302 TPS7A2033 | 入口保护与分支预稳压分开，模拟支路再经 LDO。关注压差、上电顺序和掉电保持。 |
| IEPE · 04、19–23 | U401 LT8330，U402 LT3065，U403/U404 LT3092 | 升压后滤波稳压，两路分别恒流。首件测冷启动脉冲、负载纹波、短路关断和故障锁断。 |
| 双路模拟与采样 · 05–07、24 | U501/U601 TLV9164，U502/U602 TLV9162，U701 TLV320ADC6140，U702 TMUX1111 | 两路共用采样器和时钟。重点复核输入偏置、失电钳位及恢复时间。U1201 ADS1015 用于监测。 |
| 采集与启动 · 08–11、14、17 | U801 MIMXRT1171CVM8B，U1101 W25Q64JVSSIQ | 采集缓存、启动恢复和网络发送需配套固件。历史协议仍为草案。 |
| 千兆链路 · 10、13 | U1001 KSZ9031RNXCC-TR | 核对 RGMII 延时、时钟参考平面及接收端波形，连续采集时检查丢帧。 |

## 设计演进

- [初始方案](history/architecture/circuit.md)和 [R1](history/architecture/R1_circuit.md)记录系统预算与器件候选。[R2](history/architecture/R2_circuit.md)和 [R3](history/architecture/R3_circuit.md)追踪输入保护、ADC 与高压设计。
- [R4](history/reports/P05_R4_review.md)、[R5](history/reports/P05_R5_review.md)记录掉电反例。[R6 电路](history/architecture/R6_circuit.md)与[复核](history/reports/P05_R6_review.md)说明预稳压、放电及保持控制的取舍。
- [资料索引](history/datasheets/)保留来源和散列。[历史计算与仿真表](history/validation/)对应当时版本。未收录厂商 PDF、模型、完整仿真环境或旧版 PCB。历史价格、候选料号、引脚计划和审核状态仅适用于各自版本。

## P15 验证边界

[参考平面分析](../validation/reference.csv)中 L4 RX_CLK 的近参考覆盖为 4.040 / 7.221 mm。[通道模型](../validation/channel.csv)和[含损耗模型](../validation/channel_lossy.csv)用于筛查。首件需核对过冲与建立保持时间。[模拟交叉表](../validation/analog_crossings.csv)列出 AIN2 与三条数字线的跨层交叉，建议在数字活动和静默两种工况比较噪声谱。另见[脉冲评估](../validation/pulse.csv)与[重启工况](../validation/retry.csv)。
