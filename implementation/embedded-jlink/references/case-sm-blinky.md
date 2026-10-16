# sm_blinky：Pi 会话证据

来源会话 ID：`01a12c8c-3a75-7302-bf1e-ae312d78a73b`。
原始 JSONL：`/home/sunnymatato/.pi/agent/sessions/--home-sunnymatato-projects-sm_repos-embedded-hmi--/2026-10-11T19-59-09-942Z_01a12c8c-3a75-7302-bf1e-ae312d78a73b.jsonl`。
行号为物理行号，原文件仅供追溯，不是 skill 执行依赖。

| 行号 | 原始证据 | 含义 |
|---|---|---|
| 48、60 | WSL 构建经 Windows Commander 烧录；日志含版本、VTref、目标识别 | 读取项目包装脚本，保留连接输出 |
| 48、52、229 | ELF 含调试变量及 LTO 符号；重新构建后地址改变 | 按对应 ELF 重新取址 |
| 52、56、60 | 采集覆盖复位前后，出现启动记录 | 采集就绪后复现，按运行区间分析 |
| 57、62 | `h` 后两次读 tick 均为 `0000076D` | 不能据此判断停核前卡死 |
| 421、422 | LCD 读回前有多条 `w2` 写窗口和命令 | 该采样包含外设状态修改 |
| 1233、1235 | 复位失败时旧记录仍在流；后续烧录及业务记录分别存在 | 分别验证动作成功和日志归属 |
| 1106、1110、1120 | 首次归因于 VTOR 顺序；改序后仍失败，回退后恢复并撤回归因 | 实验版本异常、回退恢复，真实机制未定 |

STM32F103ZE、SWD 4000 kHz、COM12、安装路径和 RecordID 均为历史案例参数。
Commander/UART 指导参考上述记录；GDB、RTT、SWO 和完整异常帧解码未由本案例完成硬件验证。

## 2026-10-16 实机复验

工程 HEAD `05584b2`，使用已有 ELF/HEX，未编译或烧录。宿主 Python、Commander 命令文件和原始日志均放 Windows `%TEMP%` 的独立目录；复用项目串口解码器，打开前关闭 DTR/RTS。

- Commander V6.86、探针 `69402120`：4000 kHz 连接失败，日志出现自动 connect-under-reset；1000 kHz 的下一次尝试成功。只能报告这一对结果，不能据此确定根因或把 1000 kHz 固化成默认值。
- 从 `0x08004000` 读回应用 Flash 的 200,680 B，与 ELF/HEX 转出的内容逐字节一致，才继续按 ELF 符号读 RAM。内容 SHA-256：`fa04c2e8e9912ac02f1938c9333893dd75b031b70134510b8005c38e1a3d2137`。
- `IsHalted` 前后报告未停核，tick 为 `00057072 → 00057524 → 000579D6`；COM12 共 21 条有效记录、0 校验错误、序号 17–37 连续，操作结束后仍有记录。不能据此宣称连接全过程零扰动或全部业务正常。
- 失败尝试未继续符号采样，成功尝试结束后采集线程和串口关闭。GDB、烧录、RTT/SWO 和异常恢复不在本轮验证范围内。
- 随后复测：4000、8000 kHz 均连接成功；请求 12000 kHz 时工具报告自动降至 8100 kHz。各轮 tick 增长，串口各 12 条有效记录、0 校验错误；不能把请求频率当成实际已验证频率。

本次原始证据临时位置：Windows `%TEMP%/jlink-sm-blinky-gmv6xxa2/` 下的 `identity.log`、`retry-1000/identity.log`、`retry-1000/observe.log`、`retry-1000/events.json` 和 `retry-1000/serial-summary.json`。路径用于追溯本次实验，不是后续执行依赖。

升频复测日志位于同目录的 `recheck-4000-zopvclnf/`、`recheck-8000-m1ti7y7_/`、`recheck-12000-ny22ad8m/`，分别保留 `observe.log` 与 `serial-summary.json`。
