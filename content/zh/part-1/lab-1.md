---
title: 实验 1 — 二聚体与三角形的精确对角化
lead: 从自旋矩阵到第一部分谱的一段短代码路径。
kicker: C1 中文阅读版 · 实验 1
---

## 目标

把 Heisenberg 二聚体和对称三自旋三角形写成显式矩阵，对角化，并与章节中的解析结果比较。

这是一个**教学实验**，不是 numerical claim。它不写 run manifest，也不改变 `numerical_status`。

## 模型

对 `N` 个自旋-1/2 个位点，希尔伯特空间维数是 `2^N`。

二聚体：

```text
H = J S_1 dot S_2
```

对称三角形：

```text
H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)
```

取 `hbar = 1`，默认 `J = 1`。

## 运行

在仓库根目录：

```bash
cd numerics
make run-spin
```

代码在 `numerics/spin_finite/ed.py`。它复用了 DMRG 包中的自旋算符嵌入，并加上三角形的三条边。

关键函数：

```python
from spin_finite.ed import dimer_spectrum, triangle_spectrum

print(dimer_spectrum())
print(triangle_spectrum())
```

## 预期输出

对 `J = 1`：

```text
Dimer:
  -0.750000000000
   0.250000000000
   0.250000000000
   0.250000000000
singlet-triplet gap: 1.000000000000

Triangle:
  -0.750000000000
  -0.750000000000
  -0.750000000000
  -0.750000000000
   0.750000000000
   0.750000000000
   0.750000000000
   0.750000000000
quartet-doublet gap: 1.500000000000
```

## 任务

1. 确认二聚体有一个单态和一个三重简并的三重态。
2. 确认三角形有一个四重态和两个双重态。
3. 把 `J` 改成 `-1`。哪些能量变号？哪些简并度保持不变？
4. 给二聚体加一个小磁场项 `-h (S_1z + S_2z)`，定性描述谱如何变化。
5. 解释为什么这段代码是教学检查，而不是 numerical claim。

## 这个实验不声称什么

- 它不复现论文表格。
- 它不包含各向异性、无序或热浴。
- 它不建立热力学极限结果。
- 它不改变 `formal_status`、`source_review_status` 或 `evidence_status`。

需要带 manifest 的运行，请见[数值证据页](/formal/zh/numerics/)。
