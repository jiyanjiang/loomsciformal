# LoomSci Formal self-check — 2026-12-10

Stage: **Phase 2c — spin algebra + Heisenberg dimer + first composition edge**

## Commits

```text
self-check phase 2c and correct status docs
phase 2c: add Heisenberg dimer and spin composition edge
phase 2b: add Mathlib and formalize spin algebra
phase 2a: add Lean 4.12 LoomSciPhys skeleton
```

## Automated checks

```text
python3 scripts/build.py
chapters: 2
mechanisms: 2
theorems: 9
formal_status: ['proved']
statement_audit: ['passed']

python3 -m unittest discover -s tests -v
9 tests OK

cd lean && lake build
Build completed successfully.

python3 scripts/check_lean.py
lean declarations: 22
axioms: ['Classical.choice', 'Quot.sound', 'propext']
statement mapping: ok
```

## Lean audit

All mapped declarations depend only on:

```text
propext
Classical.choice
Quot.sound
```

No `sorry` / `admit` / `native_decide` found.

## Content status

| 项 | 状态 |
|---|---|
| 章节 | 2 |
| 机制卡 | 2 |
| 定理 ID | 9 |
| Lean declarations | 22 |
| formal_status | 全部 proved |
| statement_audit | 全部 passed |
| source_review_status | 两章均 pending |
| composition_status | `cm-spin`: typed；dimer: none |
| evidence_status | 两章均 open |
| numerical_status | 两章均 not_run |

组合边：

```text
cm-spin --typed--> cm-heisenberg-dimer
```

`typed` 表示 TwoSpinState 与 singlet/triplet 基接口已明确；不是数值验证，也不是实验确认。

## 已修复

### 1. theorem ID → Lean 声明映射

每个 law 现在有：

```json
"lean_declarations": ["LoomSciPhys.pauli_algebra"]
```

`scripts/check_lean.py` 会读取这些声明，执行 `#print axioms`，并检查：

- 声明存在；
- 只允许标准三条公理；
- 不允许 `sorryAx` / `admit` / `native_decide`。

### 2. 命名空间统一

`Spin.lean` 现在也在 `LoomSciPhys` 命名空间内。  
`HeisenbergDimer.lean` 保持同一命名空间。

### 3. statement audit 记录

新增：

```text
docs/STATEMENT_AUDIT_2026-12-10.md
```

记录每个 theorem ID 对应的 Lean 声明和审计结果。  
这是**形式陈述映射审计**，不是文献来源审阅；`source_review_status` 仍为 pending。

### 4. 数据/Lean 同步检查

新增：

```text
scripts/check_lean.py
```

已通过：22 个 Lean 声明，公理审计干净。

## 仍未完成

1. `source_review_status` 仍为 `pending`；
2. `statement_audit` 目前是 agent 映射审计，缺人工签字；
3. 还没有把 `check_lean.py` 接入 CI；
4. 中文人类版 C1 尚未开始；
5. 数值检查尚未运行。

## 运行注意

**不要运行 `lake clean`。**

本次自检中 `lake clean` 触发了 Mathlib 缓存失效，随后 `lake build` 重新编译了所需 Mathlib 模块。构建最终成功，但这不符合“不做 Mathlib 源码编译”的初衷。后续只运行：

```bash
lake build
```

或：

```bash
python3 scripts/check_lean.py
```

## 今日结束节点

今日到此暂停：

```text
Phase 2c 完成
9 个 theorem ID 全部 proved
22 个 Lean declarations 公理审计通过
typed 组合边已建立
Python 9 tests OK
check_lean.py 通过
```

不做：

```text
不进入 C1 中文页
不新增章节
不运行数值/实验验证
不把 evidence 提升为 supported/confirmed
```
