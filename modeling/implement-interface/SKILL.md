---
name: implement-interface
description: 将应用代码中的若干函数接口及依赖收敛为语义范围明确的接口契约，并映射为 UML Interface 及其 attributes/operations；用于设计、裁剪或审查接口边界（interface/operation/dependency/realize）。
---

# 接口形态

接口在应用代码侧是若干函数接口的实施与依赖关系；在 UML 侧是一个语义内聚的 `Interface` 元素，包含若干 `attribute` / `operation`。

## 目标

1. 用语义明确的命名内聚若干相关函数接口，形成单一职责、可被依赖的契约。
2. 接口只暴露外部需要的操作和属性；实现细节、内部状态和调用时序留在契约之外。
3. 依赖方向保持单向；调用方依赖接口契约，而不是具体实现。
4. 代码侧的函数接口、依赖关系与 UML Interface 的成员及方向保持一致。

## 工作方式

1. **从代码侧收口**：列出实际函数接口、参数与返回、副作用和调用依赖，判断哪些属于同一个语义范围；内部实现细节或仅由单一调用方直接消费的内部步骤，不对外立接口。
2. **形成命名与语义边界**：一个 Interface 对应一个语义范围明确的契约；同一 Interface 下的 operations/attributes 必须共享该契约身份，不混入无关职责。
3. **映射到 UML**：把函数接口落为 `operation`，把暴露的属性或槽位落为 `attribute`；用 `provides`、`requires`、`dependency`、`realize` 表达提供、需要、依赖和实现关系。
4. **检查边界**：确认接口命名、成员集合和依赖方向一致；Operation 只描述契约，不写算法、私有状态、平台 API 或文件布局；没有代码函数或依赖支撑的成员不放进模型。

## 代码与模型对应

| 层面 | 表达 |
|---|---|
| 应用代码 | 若干函数接口的签名、实施及调用依赖；调用方依赖接口声明 |
| UML Interface | 语义范围明确命名的 `Interface` 元素 |
| UML members | 函数接口 → `operation`；暴露的属性/槽位 → `attribute` |
| 方向与接线 | `provides` 对外承诺；`requires` 需要外部契约；`dependency` 依赖关系；`realize` 实现关系 |

命名建议沿用项目规范：代码函数常用 `<Object>_<action>`，内部 helper 可在尾部加 `_`；UML Interface 示例使用 `I<Object>`；具体项目以既有约定为准。

## 参考模式

[references/patterns.md](references/patterns.md) 给出接口边界的纲领、层级递进与常用形态（Setter/Getter、事件驱动、Contract-Action）。

## 文件输出

未明确指定落地路径时，所有新生成文件（包括代码、笔记、报告及配套资源）写入当前所在系统的临时目录：Unix 使用 `$TMPDIR`，为空则 `/tmp`；Windows 使用 `%TEMP%`。在其下创建本任务独立子目录（下文 `<tmp-task-dir>`），返回文件绝对路径；不以当前工作区作为默认输出目录。用户明确指定路径时遵循指定。
