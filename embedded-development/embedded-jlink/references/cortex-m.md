# Cortex-M 异常上下文

仅在确认目标为 Cortex-M 且需要异常分析时读取。按实际内核支持范围使用以下寄存器，不将某一 Cortex-M 内核的寄存器集合套用到全部 Cortex-M。

- 故障快照按内核支持读取 PC/LR/xPSR、MSP/PSP、屏蔽状态及 SCB 的 ICSR/VTOR/SHCSR/CFSR/HFSR/MMFAR/BFAR；valid 位决定地址相关寄存器是否有效，先保存原始值再按手册清除状态位。
- 当前 LR 未必仍是 EXC_RETURN，当前 SP 未必指向异常前帧。结合异常入口和处理程序确定有效 EXC_RETURN、MSP/PSP 及栈帧位置。
- 基本帧包含 R0–R3、R12、LR、PC、xPSR；FPU、lazy stacking、安全扩展、对齐与压栈错误须按实际架构处理，不能固定偏移解码全部帧。
- 非精确总线错误不能仅靠 stacked PC 指认指令；结合故障状态、反汇编和操作数验证。

定义入口：[CMSIS Core Register](https://arm-software.github.io/CMSIS_6/latest/Core/group__Core__Register__gr.html)、[SCB](https://arm-software.github.io/CMSIS_6/latest/Core/structSCB__Type.html)。异常与栈帧语义以目标内核的 Arm 架构手册及芯片手册为准。
