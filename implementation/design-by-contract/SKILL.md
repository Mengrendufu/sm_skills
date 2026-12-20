---
name: design-by-contract
description: Enforce design contracts at runtime anywhere code executes, especially API entry argument checks (preconditions) and post-execution result/state checks (postconditions, invariants), plus unreachable or protocol-violating paths. Use when adding, reviewing, or hardening assertions and defensive checks to catch boundary violations, impossible states, and internal contract breaches rather than business errors.
---

# 契约式防御性编程

## Goal

识别并显式暴露违背设计契约、非业务策略的运行时错误，使程序在内部结构已被破坏时及时可观测，避免在不可信状态上继续执行而产生未定义行为或不可诊断状态；同时把可预期、可处理的外部或业务失败留给正常的返回与错误处理路径。

## 基本语义

| 情形 | 检查 |
|---|---|
| 调用方未履行进入受信任操作的义务 | `REQUIRE` |
| 成功返回时被调方承诺不成立 | `ENSURE` |
| 公开操作边界应保持的状态规则被打破 | `INVARIANT` |
| 模型或协议禁止的路径被执行到 | `ERROR` |
| 代码局部依赖的假设不成立 | `ASSERT` |
| 检查被关闭时表达式仍必须求值 | `ALLEGE` |

检查名表示语义角色，具体映射到目标语言的断言、异常、panic、trap 或调试宏；其行为由项目运行时约定决定。

## 断言还是返回错误

断言用于暴露设计契约被破坏，不用于可由调用方正常处理的外部世界或业务失败。判定以 API 的公开契约为准：先判断该失败是否属于允许的正常结果，再决定返回错误或状态，还是在关键节点做运行时检查。

具体场景、API 入口与执行后检查，以及 `bool execute_something(xxx)` 等判定示例见 [references/patterns.md](references/patterns.md) 的「断言还是返回错误」。

## 参考模式

[references/patterns.md](references/patterns.md) 提供世界失败与契约失败的区分、各检查类型的场景表，以及返回值与断言边界的 C 示例。

## 文件输出

未明确指定落地路径时，所有新生成文件（包括代码、笔记、报告及配套资源）写入当前所在系统的临时目录：Unix 使用 `$TMPDIR`，为空则 `/tmp`；Windows 使用 `%TEMP%`。在其下创建本任务独立子目录（下文 `<tmp-task-dir>`），返回文件绝对路径；不以当前工作区作为默认输出目录。用户明确指定路径时遵循指定。
