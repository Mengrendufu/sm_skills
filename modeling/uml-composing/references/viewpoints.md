# UML 建模元素选型与边界判定

本文只回答何时选用 **Package / Subsystem / Component / Interface**，以及如何判断一个责任、边界或契约应落在哪类元素上。`.umodel` 的 XML 骨架、允许子节点、命名和引用格式见 [umodel-syntax.md](umodel-syntax.md)。

建模实体固定为四种，关系固定为 `provides` / `requires` / `dependency` / `realize`；不新增第五种实体。选型依据是能力、责任、所有权和边界，不依据实现结构或表现形式的相似度。

## 四类元素的选型判据

| 元素 | 本质 | 选用条件 | 不应选用 |
|---|---|---|---|
| Package | **系统级组织边界描述** | 给能力、子系统或包建立分组、分区或依赖约束范围；可递归组织；本身不拥有独立对外承诺或运行职责 | 只为表达执行顺序、运行职责或人为增加层级 |
| Subsystem | **多逻辑实体聚合边界** | 聚合多个逻辑实体（Component 或子级 Subsystem），共同承担整体对外承诺或协作职责 | 只有单个能力承载者；只是把无关能力放在一起；没有可说明的整体承诺 |
| Component | **单一逻辑内聚体** | 独立、职责内聚、无交叉依赖的功能建模抽象；拥有该能力的状态、资源或操作语义，跨边界协作通过 Interface 表达 | 按实现结构、局部步骤或调用链拆分；内部职责与其他 Component 交叉分散；在 Component 下再嵌套 Component |
| Interface | **单一契约谓语建模** | 一个 Interface 对应一个独立契约谓语，内部可由若干共享该契约身份的动作或槽位组成；用于跨边界依赖或替换边界 | 承载实现机制、内部状态或内部辅助行为；只有单一使用者且无替换需求；把每个动作单独立成 Interface；把无关承诺混入同一 Interface |

补充说明：

- **契约谓语**是一项可独立表述的对外承诺或约束：它界定外部可以依赖的行为或状态关系。判定若干动作/槽位是否属于同一个 Interface，看它们是否共享同一契约身份、同一外部使用边界和同一替换边界。
- **“无交叉依赖”**指 Component 的内部职责不与其他 Component 形成交叉拆分；不禁止 Component 通过 Interface 和 `dependency` 与外部协作。
- `dependency` / `realize` 的目标必须是 Component / Subsystem / Interface；Package 只负责组织，不作为被依赖目标。

关系选型：

- `provides`：宿主元素对外承诺、允许别人依赖的契约。
- `requires`：宿主元素需要外部提供的契约，用于反向依赖或需要外部注入的场景。
- `dependency`：结构性使用关系，表示一方使用、持有或依赖另一方的能力。
- `realize`：实现或兑现关系，表示实现方兑现某个 Interface 的承诺。

## 选型顺序

1. **先列能力和对外承诺**：列出可以独立说明的责任、对外结果、状态或资源归属，以及需要跨参与者协作的决策。
2. **判断能力承载者数量**：
   - 只有一个完整能力承载者 → **Component**；
   - 多个承载者需要协作才能兑现整体承诺 → 先建 **Subsystem** 聚合该边界，再在内部落成 Component；
   - 只是需要把已有元素分组或约束范围 → **Package**，不要为了分组制造 Component。
3. **按契约谓语处理 Interface**：把共享同一契约身份的若干相关动作/槽位收敛为一个 Interface；不相干的承诺拆成不同 Interface，单个动作不自动成为 Interface。Interface 应归属于实际承诺主体，不复制到多个层级；内部实现细节和仅单一使用者使用且不需要替换的行为不立 Interface。
4. **确定关系**：先明确谁提供、谁需要、谁实现，再选择 `provides` / `requires` 与 `dependency` / `realize`；不要用关系边掩盖尚未决定的边界。
5. **检查层级**：若出现“只有一个 Component 的 Subsystem”“只负责转发的 Component”或“仅为分组的 Package 承担契约”，回到上一步重新判断，删除没有独立承诺的层级。
6. **记录理由**：在模型说明中写明边界理由和未决项；硬约束需要有可验证的承载，不能只靠说明文字。

## 归属规则

```text
Package
├── Package（递归分组）
├── Subsystem
│   ├── Subsystem（递归聚合）
│   ├── Component
│   │   └── Interface
│   └── Interface（整体对外契约）
└── Component
    └── Interface
```

- Package 可递归组织；Subsystem 可递归聚合；Component 按本集合建模约定是单一逻辑内聚体，不再嵌套 Component。
- Interface 应贴近其承诺主体：默认归属于拥有该契约的 Component；若契约由整组能力共同对外承诺，则归属于 Subsystem。仅为分组的 Package 不承载 Interface。
- Interface 是契约谓语，不是独立运行的能力载体；它表达外部如何使用这项能力，不表达能力内部如何实现。
- 同一契约谓语只定义一次，避免在 Component、Subsystem 或 Package 之间复制。

## 边界混淆判定

| 需要区分 | 判定问题 | 选择 |
|---|---|---|
| Package 与 Subsystem | 这里是系统级分组描述，还是多个逻辑实体共同承担整体承诺的聚合边界？ | 仅分组或约束范围 → Package；有整体承诺和协作 → Subsystem |
| Subsystem 与 Component | 这是一个完整能力，还是多个逻辑实体的聚合？ | 单一能力归属 → Component；多个承载者协作 → Subsystem + Components |
| 单个 Component 是否要包一层 Subsystem | 是否存在独立于该 Component 的整体承诺或协作职责？ | 没有 → 不包层，直接使用 Component |
| Component 与 Interface | 这里拥有状态、资源或实现机制，还是提供外部可依赖的契约谓语？ | 状态、资源和机制 → Component；外部契约 → Interface |
| Interface 与单个动作 | 这些动作/槽位是否共享同一契约谓语？ | 共享同一契约身份 → 同一个 Interface；互不相关的承诺 → 拆成不同 Interface；单个动作不自动成为 Interface |
| 是否需要 Interface | 是否存在跨边界依赖或替换需求？ | 跨边界、需替换 → Interface；内部且仅单一使用者 → 不立 Interface |
| `provides` 与 `requires` | 这是宿主向外承诺，还是宿主需要外部提供？ | 向外承诺 → provides；需要外部契约 → requires |
| `dependency` 与 `realize` | 这是使用/依赖，还是实现/兑现契约？ | 使用或持有 → dependency；实现契约 → realize |
| Interface 归属 | 谁对该契约谓语的承诺负责？ | 归 Component；整体聚合承诺归 Subsystem；不要复制契约 |

## 候选边界的识别

从可独立说明的责任与对外承诺识别能力边界。状态、资源及生命周期的归属，以及跨参与者的协作决策，都可以成为建立边界的依据；单一实现细节或局部调用链不足以单独确立边界。

先明确谁组织能力、谁协调协作、谁兑现具体承诺，再按选型判据落在 Package、Subsystem 与 Component 上；接口契约只有在边界和所有权清楚后，才落到 Interface 的单一契约谓语及 `provides` / `requires` 上。若多个方案同样成立，应把差异作为未决项提出，不静默选择。
