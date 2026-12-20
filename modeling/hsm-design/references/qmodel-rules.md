# `.qmodel` 规则与校验说明

以 sm_hub `crates/qmodel-core` 的 `xml.rs`、`check.rs`、`codegen.rs` 和 `xtask` 为准。模型文件是权威文本；sm_hub 的编辑操作和 `xtask` 都围绕它工作。

## 文件骨架

```xml
<?xml version="1.0" encoding="UTF-8"?>
<model format="qmodel-1" framework="qpc" codegen="Rust">
    <package name="project">
        <class name="FlowCtx">
            <attribute name="mode" type="&amp;'static str" visibility="private"/>
            <statechart evt="FlowEvt">
                <initial target="idle"/>
                <state name="idle">
                    <tran trig="START" target="running"/>
                </state>
                <state name="running"/>
            </statechart>
        </class>
    </package>
    <file path="../src/machines/flow.rs">
        <text><![CDATA[
$declare_ao${project::FlowCtx}
$define_sm${project::FlowCtx}
        ]]></text>
    </file>
</model>
```

- 根元素必须是 `<model format="qmodel-1">`；`framework` 必填，值为 `qpc` 或 `qpcpp`；`codegen` 可选，值为 `C` 或 `Rust`（sm_hub 缺省按 `Rust`）。
- XML 声明建议保留；块元素（`doc` / `prologue` / `entry` / `exit` / `action` / `guard` / `code` / `text`）内容使用 `<![CDATA[...]]>`；块内不能出现 `]]>`；多个 CDATA 会产生 warning；非块元素不能有文本。
- 模型必须保持 canonical 形式（以 `xml.rs` 的 canonical writer 为准）：固定属性顺序、规定的子节点顺序和空行，`is_zero` 元素不缩进、其余元素按 writer 输出缩进；不遵守会产生 canonical warning 或结构错误。直接手写模型时以 sm_hub 保存结果或 `xtask check` 为准。

## 元素与允许子节点

| 元素 | 常用属性 | 允许直接子节点 |
|---|---|---|
| `model` | `format`, `framework`, `codegen` | `doc`, `package`, `file` |
| `package` | `name` | `doc`, `trace`, `attribute`, `operation`, `class`, `package` |
| `class` | `name`, `super` | `doc`, `trace`, `attribute`, `operation`, `statechart` |
| `attribute` | `name`, `type`, `visibility`, `modifiers` | `doc`, `trace`, `code` |
| `operation` | `name`, `type`, `visibility`, `modifiers` | `doc`, `trace`, `param`, `code` |
| `statechart` | `evt` | `doc`, `initial`, `state` |
| `state` | `name`, `super` | `doc`, `trace`, `prologue`, `entry`, `exit`, `initial`, `history`, `tran` |
| `initial` | `target` | `action` |
| `history` | `type`, `target` | `action` |
| `tran` | `trig`, `target`, `via` | `doc`, `trace`, `action`, `choice`, `else` |
| `choice` | `target`, `via` | `guard`, `action`, `choice`, `else` |
| `else` | `target`, `via` | `action`, `choice`, `else` |
| `file` | `path` | `doc`, `text` |
| `trace` | `ref` | 无 |
| `param` | `name`, `type` | 无 |

子节点必须符合上表；`choice`/`else` 只能作为分支使用，且 `choice` 必须恰好包含一个 `<guard>`。

## 状态机校验规则

### 命名与引用

- 每个 class 内的 package/class 名称不可重复；class 的 attribute/operation 名称不可重复。
- 同一 class 的所有 statechart 中，state 名称不可重复（`check.rs` 按 class 汇总）。
- `super` 必须引用同一状态机内的 state；`super` 链不能成环。
- 所有 `target` 必须引用同一状态机内的 state；`target` 缺失表示内部转换（handled，不迁移状态）。
- `initial` / `history` 的 target 必须是其宿主 state 的后代；状态机顶层 `initial` 没有宿主限制，但建议指向顶层 state。
- `via` 只允许 `"history"`，且必须同时有 `target`；目标 state 必须有 `<history>`。
- 子状态机中不能引用另一个状态机的状态名。

### 结构与分支

- 每个 `<statechart>` 必须恰好有一个顶层 `<initial>`。
- `<history>` 只能出现在有子状态的复合 state 中；history 的 target 必须是该 state 的后代。
- 同一 state 中 trigger 名称不能重复；重复的 trigger 应改为同一转换内的 `<choice>/<else>` 分支。
- trigger 是用逗号分隔的信号名，信号名须匹配 `[A-Za-z_][A-Za-z0-9_]*`；一个 trigger 列表中不能重复。
- `CATCH_ALL` 不能和其他 trigger 混用；在代码生成中对应默认分支处理。
- 有 `<choice>/<else>` 的 `<tran>` 不能有自己的 `target`；`<else>` 不能脱离 `<choice>` 出现。
- `<else>` 必须是同级分支的最后一个，且同级最多一个；`<choice>` 必须恰好一个 `<guard>`。
- 分支要么有 `target`，要么嵌套 `<choice>/<else>`，不能两者都有。

### 警告项

- state 从未被初始、历史或转换进入：`state "..." is never entered`。
- state 定义顺序不符合父状态→子状态树序：`states are not in tree order`。
- 非 canonical 模型：`not in canonical form`。
- 块内容不在 CDATA、块有多个 CDATA section。
- `xtask check` 只有 error 会失败，但 warning 也应修掉再生成；模型必须重新保存为 canonical 形式。

## 代码生成约定

- `qmodel_core::codegen` 支持的指令：`$declare_ao${Pkg::Class}`、`$define_sm${Pkg::Class}`、`$declare_sm${Pkg::Class}`、`$declare${...}`、`$define${...}`；旧 `$define_ao` 为空操作。
- C：`$declare_ao` 生成 context struct（`type="SM_Hsm"` 的成员优先放在最前，供 HSM 容器指针使用）；`$define_sm` 生成状态描述和 handler；`$declare_sm` 生成前向声明。
- Rust：`$declare_ao` 生成 context struct；`$define_sm` 生成 `impl HsmTrait` 和状态函数；`$declare_sm` 当前为空操作。事件 enum、effect enum、包装器和测试写在 `<file><text>` 的手写模板中。
- trigger 转成事件分支时使用 `<trigger>_SIG`：`trig="START"` 对应目标语言事件 enum 的 `START_SIG` 变体（Rust/C 均按此约定）；模型 trigger 中不要额外写 `_SIG`，除非目标项目的事件命名本来就带它。
- 生成的 `.rs`/`.c` 文件写入 `<file path>` 指定的相对路径（相对模型文件目录）；sm_hub 拒绝绝对路径和反斜杠；生成后文件设为只读，不直接编辑，改模型后重新生成。
- 生成前先 `check`；修改模型后执行 `cargo run -p xtask -- check` 和 `cargo run -p xtask -- gen`（或 sm_hub 的 Generate），再运行模板中的流程测试。
