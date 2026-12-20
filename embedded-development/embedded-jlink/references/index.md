# 资料索引

只查当前任务所需条目。在线文档可能与当前工具版本不同，参数和命令以本机工具版本与帮助为准；Commander 命令文件与 J-Link Script File 语法不同。

| 场景 | 权威入口 | 查阅内容 |
|---|---|---|
| 连接、烧录、读写、转储 | [SEGGER Commander](https://kb.segger.com/J-Link_Commander) | 探针选择、复位策略、LoadFile、VerifyBin、SaveBin、mem8/16/32；本机 `?` 或帮助核对版本 |
| 调试服务与附加 | [SEGGER GDB Server](https://kb.segger.com/J-Link_GDB_Server) | 启动参数、monitor、端口、附加和断开行为 |
| 断点、观察点、调用栈、转储 | [GNU GDB](https://sourceware.org/gdb/current/onlinedocs/gdb.html/) / [ARM 说明](https://sourceware.org/gdb/current/onlinedocs/gdb.html/ARM.html) | 远程调试、硬件资源、表达式、内存范围及架构差异 |
| RTT | [SEGGER RTT](https://kb.segger.com/RTT) | 控制块、通道、缓冲模式、后台访问条件及采集工具 |
| SWO/ITM | [SEGGER SWO](https://kb.segger.com/SWO) | 硬件支持和接收工具；配置命令见 Commander / GDB Server |
| Cortex-M 寄存器 | [Arm CMSIS Core Register](https://arm-software.github.io/CMSIS_6/latest/Core/group__Core__Register__gr.html) / [SCB](https://arm-software.github.io/CMSIS_6/latest/Core/structSCB__Type.html) | 寄存器定义；异常帧和故障位语义仍以实际内核架构手册为准 |

项目侧需按问题读取：链接脚本/映射文件、bootloader 交接代码、芯片/外设手册、RTOS 上下文切换实现和日志协议。外部存储器的地址映射、loader 以及特殊上电条件不能由 J-Link 命令推定。

架构专项当前仅整理 [Cortex-M 异常上下文](cortex-m.md)。其他目标从项目确认具体内核与 ABI，再查对应架构手册、异常入口和厂商调试文档；CMSIS、EXC_RETURN 与 SWO/ITM 不作为跨架构默认能力。
