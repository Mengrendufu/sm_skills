# sm_skills

个人、可迁移、工具无关的 Agent Skills 集合。按主要任务与交付分类，目录结构为 `<category>/<skill-name>/SKILL.md`。

## `design` — 设计与决策

澄清方案、划分边界、确定接口。

| Skill | 简述 |
|---|---|
| `grill-me` | 按设计树逐轮盘问并压力测试方案 |
| `zoom-out` | 以顶层包/模块视野拆解系统交互边界 |

## `modeling` — 建模与设计体系约束

以 `sm_hub` 为承载点的建模与设计体系：约束 UML 架构与接口契约，并规范 HSM 状态机设计。

| Skill | 简述 |
|---|---|
| `implement-interface` | 把函数接口与依赖收敛为语义明确的 UML Interface |
| `uml-composing` | 与用户结对搭建 UML 架构 |
| `hsm-design` | 按 sm_hub `.qmodel` 规则设计 HSM 状态机并生成代码 |

## `implementation` — 实现与契约检查

把语义落实到运行时代码，识别并检查违约。

| Skill | 简述 |
|---|---|
| `design-by-contract` | 识别会结构性坍塌的契约违约，并在运行时拦住 |

## `embedded-development` — 嵌入式开发

面向嵌入式目标的烧录、运行观测、调试、故障取证与恢复。

| Skill | 简述 |
|---|---|
| `embedded-jlink` | 使用 SEGGER J-Link 完成烧录校验、观测、调试与故障取证 |

## `visualization` — 图形表达

将概念、关系、流程或数据呈现为 HTML 视觉解释。

| Skill | 简述 |
|---|---|
| `show-me` | 以 HTML 呈现视觉解释，按需使用 Mermaid、PlantUML 或其他绘图工具 |

## `context` — 知识与上下文管理

操作笔记、迁移工作上下文。

| Skill | 简述 |
|---|---|
| `obsidian-master` | 通过本地 CLI 操作 Obsidian vault |
| `handoff` | 跨会话迁移关键上下文 |
