---
title: 实验 3 — SSH 链的谱、零模与手征检查
lead: 用一段短代码检查第三部分的有限矩阵结论。
kicker: C1 中文阅读版 · 实验 3
---

## 目标

构造六格点开放 SSH 链，对角化单粒子哈密顿量，检查手征对称性、零模计数和边缘局域化，并打印局域二聚体 Fock 块的四个本征值。

这是一个**教学实验**，不是 numerical claim。它不写 run manifest，也不改变 `numerical_status` 或 `source_review_status`。

## 模型

统一偶数长度开链有 `2M + 2` 个格点，跃迁依次为 `v, w, v, w, ..., v`，开边界条件。

实验默认取：

```text
M = 2, 六格点, v = 0, w = 1
```

手征算符为

```text
Gamma = diag(1, -1, 1, -1, ...)。
```

在 `v = 0` 时，非边缘格点形成二聚体 `(1,2), (3,4)`；两条边缘 `0, 5` 是零模。局域二聚体 Fock 块包含空态、两个单粒子态和满占据态，其解析谱是 `0, w, -w, 0`。

## 运行

在仓库根目录：

```bash
cd numerics
make run-ssh-lab
```

代码在 `numerics/ssh_chain_lab/spectrum.py`，并复用 `numerics/ssh_chain_ed/model.py` 中的单粒子 SSH 矩阵。

关键函数：

```python
from ssh_chain_lab.spectrum import analyze_single_particle, dimer_fock_block

print(analyze_single_particle(M=2, v=0.0, w=1.0))
print(dimer_fock_block(1.0))
```

## 预期输出

```text
C1 Part III SSH teaching lab (not a numerical claim)
M=2, sites=6, v=0, w=1
single-particle spectrum:
  -1.000000000000
  -1.000000000000
   0.000000000000
   0.000000000000
   1.000000000000
   1.000000000000
chiral residual: 0.000e+00
zero-mode count: 2
max zero-mode edge weight: 1.000000000000
v=0 spectrum error: 0.000e+00
dimer Fock block eigenvalues (w=1):
  -1.000000000000
   0.000000000000
   0.000000000000
   1.000000000000
v=0.25 zero-mode count: 0
```

## 任务

1. 确认六格点在 `v = 0, w = 1` 时的谱是两个零模加两对 `±1`。
2. 确认手征残差在浮点误差范围内为零。
3. 确认零模计数为 2，且零模的最大边缘权重为 1。
4. 确认局域二聚体 Fock 块的谱是 `-1, 0, 0, 1`，对应解析 `0, w, -w, 0`。
5. 把 `v` 改成 `0.25`，确认零模计数变为 0。
6. 尝试把 `M` 改成 `1` 或 `3`，预测零模个数和 `v = 0` 单粒子谱，再用代码检查。
7. 说明为什么这个实验不是 evidence 层的 numerical claim，以及它不能支持什么物理结论。

## 这个实验不声称什么

- 它不复现论文表格，也不产生 run manifest。
- 它不建立热力学极限、绕数或体-边对应。
- 它不证明所有全局乘积态的张量积分解和能量可加性。
- 它不改变 `formal_status`、`statement_audit`、`source_review_status`、`numerical_status`、`reproduction_status` 或 `evidence_status`。

需要带 manifest 的运行，请见[数值证据页](/formal/zh/numerics/)；本实验对应的事实边界见[形式化状态页](/formal/zh/status/)。
