# LoomSci Formal self-check — 2026-12-10

Stage: **Phase 2c — spin algebra + Heisenberg dimer + first composition edge**

## Commits

```text
45f30f0 phase 2c: add Heisenberg dimer and spin composition edge
0e1c412 phase 2b: add Mathlib and formalize spin algebra
f0cae77 phase 2a: add Lean 4.12 LoomSciPhys skeleton
```

## Automated checks

### Python / agent data

```text
python3 scripts/build.py
chapters: 2
mechanisms: 2
theorems: 9
formal_status: ['proved']
statement_audit: ['passed']

python3 -m unittest discover -s tests -v
9 tests OK
```

### Lean

```text
cd lean
lake build
Build completed successfully.
```

```text
Lean 4.12.0
Mathlib v4.12.0
.lake: 4.8 GB
Mathlib package: 4.6 GB
```

### Kernel audit

Checked declarations:

```text
pauli_algebra
spin_commutation
casimir_spin_half
sz_up
sz_down
ladder_plus_down
ladder_plus_up
ladder_minus_up
ladder_minus_down
two_spin_singlet_sq
two_spin_triplet0_sq
two_spin_triplet_plus_sq
two_spin_triplet_minus_sq
two_spin_singlet_sz
two_spin_triplet0_sz
two_spin_triplet_plus_sz
two_spin_triplet_minus_sz
LoomSciPhys.twoSpinDot_singlet
LoomSciPhys.twoSpinDot_triplet0
LoomSciPhys.twoSpinDot_triplet_plus
LoomSciPhys.twoSpinDot_triplet_minus
LoomSciPhys.dimer_singlet_energy
LoomSciPhys.dimer_triplet0_energy
LoomSciPhys.dimer_triplet_plus_energy
LoomSciPhys.dimer_triplet_minus_energy
LoomSciPhys.dimer_energy_gap
```

All depend only on:

```text
propext
Classical.choice
Quot.sound
```

No `sorry` / `admit` / `native_decide` found in the Lean sources.

## Content status

| 项 | 状态 |
|---|---|
| 章节 | 2 |
| 机制卡 | 2 |
| 定理 ID | 9 |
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

## 发现的问题

### 1. `lean_file` 只到文件，不到声明

机制卡里每个定理只有：

```text
lean_file: LoomSciPhys/Spin.lean
```

没有记录具体 Lean 声明，例如 `pauli_algebra`、`sz_up`、`sz_down`。  
一个 theorem ID 可能对应多个 Lean lemma，目前无法从数据直接审计映射。

建议增加：

```json
"lean_declarations": ["pauli_algebra"]
```

### 2. `statement_audit: passed` 没有审计记录

数据标成 passed，但仓库里没有记录：

- 谁审的；
- 审的是哪条陈述；
- 对照的是哪段英文/来源；
- 是否有 flagged 项。

建议增加 `statement_audit` 证据，或在拿到证据前降回 `pending`。

### 3. 命名空间不一致

`Spin.lean` 的声明在根命名空间：

```text
pauli_algebra
sz_up
two_spin_singlet_sq
```

`HeisenbergDimer.lean` 在：

```text
LoomSciPhys.dimer_singlet_energy
```

这能编译，但不利于库的长期命名和复用。建议把 Spin 也收进 `LoomSciPhys` 命名空间。

### 4. source review 仍是 pending

`source_review_status: pending` 与 `statement_audit: passed` 并存。  
形式陈述审计不等于来源审阅；两者应分别补齐。

### 5. 没有 CI 把 Python 数据和 Lean 绑定

当前 `lake build` 能证明 Lean 代码通过，但 Python 测试不知道：

- 每个 theorem ID 对应哪些 Lean 声明；
- 声明是否存在；
- 公理审计是否通过。

建议增加一个 `scripts/check_lean.py` 或 CI job，读取 `lean_declarations`，调用 `#print axioms`，并对照 `data/en/theorems.json`。

## 结论

已经完成：

```text
Phase 0/1 机制卡
Phase 2a Lean 工具链
Phase 2b Spin 形式化
Phase 2c Heisenberg dimer + typed 组合边
```

Lean 侧当前是可信的：

- build 通过；
- 无 sorry；
- 公理审计通过；
- 9 个 theorem ID 全部 proved；
- 物理证据仍 open。

但还不能把项目称为“完整可审计”：

- 缺少 theorem ID → Lean 声明映射；
- 缺少 statement audit 证据；
- 命名空间不统一；
- 没有数据/Lean 同步 CI。

## 下一步优先级

1. 给每个 law 加 `lean_declarations`；
2. 把 Spin 移入 `LoomSciPhys` namespace；
3. 补 `statement_audit` 记录；
4. 增加 `check_lean.py` / CI；
5. 再进入 C1 中文人类版。
