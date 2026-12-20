# `.umodel` 语法与命名细则

以 sm_hub 的 `umodel-1` 解析、校验和编辑实现为准。建模讨论可先用自然语言收敛，但落成 `.umodel` 前必须满足以下规则，避免返工。

## 文件骨架

```xml
<?xml version="1.0" encoding="UTF-8"?>

<umodel format="umodel-1">
    <package name="Project">
        <subsystem name="Core">
            <component name="Workspace">
                <interface name="IWorkspace" role="provides">
                    <operation name="open(file)" type="bool"/>
                    <note><![CDATA[
契约说明写在这里。
                    ]]></note>
                </interface>
            </component>
        </subsystem>
        <note><![CDATA[
组织边界说明。
        ]]></note>
    </package>

    <dependency from="Project::Core::Workspace" to="Project::Core::Workspace::IWorkspace" label="calls"/>
    <realize from="Project::Core::Workspace" to="Project::Core::Workspace::IWorkspace"/>
</umodel>
```

- 根元素必须是 `<umodel format="umodel-1">`；`format` 只接受 `umodel-1`。
- XML 声明（`<?xml version="1.0" encoding="UTF-8"?>`）缺失只产生 warning，建议始终写；canonical 输出包含它。
- 不允许 `DOCTYPE`、处理指令、多个根元素；`<!-- 注释 -->` 会产生 error 并被丢弃，说明文字用 `<note>`。
- 文本只允许出现在块元素 `<note>` / `<code>` 中，块内容用 `<![CDATA[...]]>`；`]]>` 不能出现在内容里。普通元素的文本或未转义的 `&` / `<` 会解析失败。
- 属性值用双引号或单引号；值内 `&`、`<`、`"` 必须转义。同一元素不能重复属性。
- 空元素用 `<tag .../>`。canonical 格式使用 4 空格缩进、固定属性顺序，并在 package/subsystem/component/interface/note 前加空行；经 sm_hub 编辑保存后以它的规范化结果为准，不要依赖手写空白。

## 元素、属性与子节点

| 元素 | 允许属性 | 必填 | 允许直接子节点 | 用途 |
|---|---|---|---|---|
| `umodel` | `format` | `format="umodel-1"` | `package` / `subsystem` / `component` / `interface` / `dependency` / `realize` | 模型根 |
| `package` | `name` | `name` | `package` / `subsystem` / `component` / `interface` / `note` | 组织与依赖边界 |
| `subsystem` | `name` | `name` | `subsystem` / `component` / `interface` / `note` | 聚合能力 |
| `component` | `name` | `name` | `component` / `interface` / `note` | 叶子能力；建模约定上不嵌套 Component |
| `interface` | `name`, `role` | `name` | `note` / `attribute` / `operation` | I/O 契约；通常归属于 Component |
| `attribute` | 自由形态（惯用 `name`, `type`） | 惯用 `name` | 自由形态（惯用 `note`） | 接口成员/属性文档 |
| `operation` | 自由形态（惯用 `name`, `type`） | 惯用 `name` | `note` / `code` 或自由扩展标签 | 接口动作规格文档 |
| `dependency` | `from`, `to`, `label` | `from`, `to` | `note` | 结构性依赖；只能放在根级 |
| `realize` | `from`, `to`, `label` | `from`, `to` | 无（当前校验禁止子节点） | 实现/接线关系；只能放在根级 |
| `note` | 无 | 内容 | 无（块元素） | 补充说明 |
| `code` | 无 | 内容 | 无（块元素） | operation 下的代码说明 |

补充约束：

- `interface` 的 `role` 只能是 `provides` 或 `requires`；省略时按 `provides` 展示。其它值报 error。
- `dependency` / `realize` 必须直接位于 `<umodel>` 下，不能嵌在 package/component 中；它们不是 `<interface>` 的子节点。
- `dependency` 可以带一个 `<note>`；`realize` 当前不接受 `<note>` 子节点。
- `attribute` / `operation` 及其内部按“自由形态文档成员”处理：校验器不检查其属性名和嵌套标签，也不参与代码生成。惯用写法保持 `name`/`type` 或 `<note>`/`<code>`，不要把未声明的复杂 XML 当作可靠契约结构。
- `operation` 下的 `<code>` 用 CDATA 块表达说明/片段；`attribute` 与 `operation` 至少应有非空 `name`，同级同名成员会收到 duplicate warning，UI 选择也会歧义，应避免。
- `note` 在 `package`/`subsystem`/`component`/`interface`/`attribute`/`operation`/`dependency` 下可用；不要给 note 写属性。

## 命名规则

命名校验作用于 `package`、`subsystem`、`component`、`interface`：

- 正则：`^[A-Za-z_][A-Za-z0-9_.-]*$`（首字符 ASCII 字母或下划线，后续允许字母数字、`_`、`-`、`.`）。
- 必填 `name`，不允许空字符串。
- 同一父级下命名元素不能重名；否则报 duplicate sibling name error。
- 同一父级下 `attribute` / `operation` 同名的，按 warning 处理并应消除。
- 推荐命名：`package` / `subsystem` / `component` 使用能力导向的 PascalCase（如 `SmHub`、`Core`、`DocumentStore`）；`interface` 使用 `I` 前缀的 PascalCase（如 `IWorkspace`、`IDocument`、`ICodec`），这是约定而非校验器强制前缀；`operation` 用动作名加可选参数（如 `open(file)`），`attribute` 用简单标识符，具体大小写沿用项目已有代码规范。
- 同一项目中同类元素保持同一种命名风格。
- `attribute` / `operation` 的 `name` 不在上述严格校验范围内，但必须非空且可读；operation 名称可带参数文本，如 `open(file)`，类型放 `type="bool"`。
- 名称中出现 `::` 会破坏引用路径解析；需要限定时用路径引用，不要在名称里写 `::`。

## 引用规则

`dependency` / `realize` 的 `from` 和 `to`：

- 必须是已声明的命名元素（`package` / `subsystem` / `component` / `interface`），且不能指向自己；空引用报 error。
- `to` 目标只能是 `component` / `interface` / `subsystem`（不能直接指向 `package`）。
- 支持两种写法：
  1. 短名：仅当全局唯一时可用；
  2. 限定路径：从根开始的 `Pkg::Sub::Component::Interface`，每一段是祖先命名元素。
- 短名重复会出现 ambiguous；未知元素、缺少冒号层级都会报 error，落稿前用 sm_hub 校验。
- 建议跨 subsystem/package 的依赖一律写限定路径，减少重命名或重名后的返工成本。
- `from` 指向提供依赖的一方，`to` 指向被依赖的接口或元素；用 `label` 写明语义（如 `owns`、`borrows`、`lends`、`calls`），不要留无语义依赖边。

## Interface 角色与关系语义

- `role="provides"`：宿主 Component/元素对外承诺的接口；调用方通过 `dependency` 依赖该接口。
- `role="requires"`：宿主 Component/元素需要外部提供的契约，常见于反向依赖/Contract-Action；提供方通过 `realize` 或等效接线兑现，环外完成注入。
- `dependency`：结构性调用/持有/借用关系，方向从依赖方到被依赖方；目标必须是 component/interface/subsystem。
- `realize`：实现/提供关系，方向从实现方到被实现的 Interface（或反向依赖接线）；目标规则同 `dependency`。
- 关系行只写在 `<umodel>` 根下；接口成员只承载规格，不写算法、私有状态、平台 API 或文件布局。

## 校验与编辑行为

- sm_hub 打开 `.umodel` 时执行解析和结构/引用校验；保存、Inspector 编辑、增删节点后会重新校验。报错时不要靠手工绕过，先修正模型。
- Inspector 重命名命名元素时会同步更新引用：原短名唯一则保留短名，否则改为限定路径。
- 将元素切换为 `interface` 以外的 kind 时会移除 `role`；`role` 仅对 interface 有意义。
- `dependency` / `realize` 的 `label` 可空；清空后属性被移除。
- 需要新增/变更模型时，优先用 sm_hub 的元素/关系操作生成规范化文本；手工编辑后至少运行一次 sm_hub 校验，确认无 error/warning。
