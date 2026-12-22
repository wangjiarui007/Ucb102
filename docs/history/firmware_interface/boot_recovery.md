> 历史设计记录，仅供追溯。最终用料见 [P15 BOM](../../../manufacturing/BOM.csv)。

> P05 原版记录。冲突项请采用 [R1 修订](../reports/P05_R1_review.md) 和 [R1 电路](../architecture/R1_circuit.md)。

# 启动与恢复 · FUNCTIONAL_EQUIVALENT
45 个球位（历史引用，未收录） 用官方 B 版球位表和 SDK 复用宏筛查。无重复不保证启动绑带、电源或硅版本正确。

* 3.3 V W25Q64JVSSIQ 接 FlexSPI1 A（SD_B2），CS、WP、HOLD 分别 10k 上拉，DQS 预留不接 NOR，紧邻 100 nF + 1 µF。先单线低速识别 JEDEC ID，再校验 QE、FCB、启动偏移与 ROM 四线读模式。启动电阻组与显示组复用脚隔离。
* BOOT_MODE[1:0] 由 T7/P6 两路 10k 绑带和跳帽选择。正常内部启动和 Serial Downloader 两档，按 B 版 ROM 章节确认编码再装阻，禁止熔丝锁定。独立按钮拉低 POR_B，监控器开漏输出，电源和时钟稳定后释放。TEST_MODE 固定正常态。
* Cortex 10 针候选顺序为 VTref、SWDIO/TMS、GND、SWCLK/TCK、GND、SWO/TDO、KEY、TDI、GND、复位。核对 JTAG_MOD 和调试复用。UART1 TX、RX、GND 为 3.3 V。烧录后比对 Flash 内容、冷启动、串口版本和看门狗恢复。
* USB-C CC1/2 分别 5.1k 下拉，D+/D− 同名合并后低容防护至 USB1，90 Ω 差分。VBUS 仅按原厂 USB 域供电与检测，不并到 5V_A。验证独立 12 V 断开时无反灌。损坏应用头后切下载档、复位、确认 ROM 枚举、加载 RAM Flashloader、擦写和校验，再回正常档冷启动。若枚举失败用调试口恢复。未做硬件验证。

