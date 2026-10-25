# UML 组织边界、能力承载与协调职责

以下定义本集合采用的建模约定，用于讨论职责、归属与接口；应用时与目标项目的建模规范对齐。

## 建模视角

| 元素        | 视角     | 回答的问题                     |
|---          |---       |---                             |
| Package     | 组织边界 | 能力如何归组，依赖受什么约束？ |
| Subsystem   | 聚合能力 | 哪组能力共同兑现一个对外承诺？ |
| Component   | 叶子能力 | 谁直接承载一项完整能力？       |
| Interface   | I/O 契约 | 外部如何使用这个能力？         |

## 协调职责与能力承载

Orchestrator 表达参与者之间的协调职责：根据事件和结果推进整体过程，
管理参与条件、协作次序与完成条件。具体能力承担各自的状态、资源和
操作语义，并通过契约向协调者提供可依赖的结果。

协调者承担协作层面的决策，参与者承担能力内部的决策。边界应使整体
过程可追溯，同时让各项能力能够在自身契约内被理解、验证和替换。
职责划分依据语义与所有权，不以业务逻辑和调度逻辑的浓淡分类。

Orchestrator 是职责视角，不新增固定的 UML 元素类型。按其实际能力
边界，可由 Component 承载，也可体现为 Subsystem 的整体协调职责。
持有参与者引用或调用其接口，不自动构成对参与者的包含或生命周期
所有权；这些关系应分别建模。

Package 组织上述能力及其依赖关系。运行中的协调行为应落实到有明确
责任的能力承载者，不能仅凭 Package 的分组关系推导执行次序。

## 视角切面图

四元素按组织、承载与契约三个视角理解，协调职责落实在能力承载者上。

```
┌─ Band 1 ─ Package :: 组织与依赖边界
│    应用层 / BSP 层 / PORTS 层 / 内核层 / BackEnd / FrontEnd / …
│
├─ Band 2 ─ Subsystem :: 聚合能力 ＆ Component :: 叶子能力
│    协调职责：参与条件 · 协作次序 · 结果汇合
│    具体能力：状态与资源归属 · 操作语义 · 对外承诺
│
└─ Band 3 ─ Interface :: I/O 契约
     Operations（规格声明）/ Method（具体实现）
```

Scope 链：`Package >> Subsystem > Component >> Interface`
（>> 为层级大跳，> 为聚合内小跳，>> 为契约跨界面）

## 归属层级树

```
uml-model
├── package :: 组织与依赖边界
│   ├── diagram
│   ├── package …            （分组递归）
│   ├── subsystem :: 聚合能力
│   │   ├── diagram
│   │   ├── package
│   │   ├── subsystem …      （聚合递归）
│   │   ├── component :: 叶子能力
│   │   │   └── interface    （随宿主生灭）
│   │   └── interface :: diagram-exposed
│   ├── component :: 叶子能力
│   │   └── interface
│   └── interface :: diagram-exposed
```

要点：
- Package 间通过依赖线表明结构性通信依赖。
- Component 是叶子，不递归；唯一允许的子节点是 Interface。
- Subsystem 可递归嵌套。
- Interface 只由 Component 实现，可由其所属的 Subsystem 和 Package 在 diagram 暴露:
  - Package -- `<<expose>>` --> Interface
  - Subsystem -- `<<expose>>` --> Interface
  - Compoent -- `<<realize>>` --> Interface

## 候选边界的识别

从可独立说明的责任与对外承诺识别能力边界。状态、资源及生命周期的
归属，以及跨参与者的协调决策，都可以成为建立边界的依据；单纯出现
一个函数、数据结构或调用链，不足以单独确立边界。

先明确谁组织能力、谁协调协作、谁兑现具体承诺，再按聚合关系选择
Package、Subsystem 与 Component。协调职责与具体能力具有同等的
建模地位，粒度取决于其责任是否完整、边界是否有意义。
