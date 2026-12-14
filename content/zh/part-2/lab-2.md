---
title: 实验 2 — Fock 空间、CAR 与 SSH 二次量子化
lead: 从占据数矩阵到一粒子扇区的一段短代码路径。
kicker: C1 中文阅读版 · 实验 2
---

## 目标

构造有限占据基，写出产生/湮灭算符，验证 CAR，并把四格点 SSH 单粒子哈密顿量提升到 Fock 空间。

这是一个**教学实验**，不是 numerical claim。它不写 run manifest，也不改变 `numerical_status`。

## 模型

对 `N` 个费米模式，占据基用整数 `0 ... 2^N - 1` 表示：

```text
bit i = 1  <=>  模式 i 被占据
```

产生/湮灭算符包含费米子符号。对四格点 SSH 链：

```text
H_F = sum_{i,j} h_ij a_i^dagger a_j
```

其中 `h` 是单粒子 SSH 哈密顿量。

## 运行

在仓库根目录：

```bash
cd numerics
make run-fock
```

代码在 `numerics/fock_space/car.py`。

关键函数：

```python
from fock_space.car import fock_dimension, car_residual, ssh_fock_hamiltonian

print(fock_dimension(4))
print(car_residual(4))
```

## 预期输出

```text
Fock dimension (N=4): 16
CAR residual: 0.000e+00
One-particle SSH spectrum:
  -1.618033988750
  -0.618033988750
   0.618033988750
   1.618033988750
Fock one-particle-sector spectrum:
  -1.618033988750
  -0.618033988750
   0.618033988750
   1.618033988750
```

## 任务

1. 确认四模 Fock 空间维数是 16。
2. 确认 CAR 残差在浮点误差范围内为零。
3. 解释一粒子扇区为什么回到单粒子 SSH 谱。
4. 把 `v` 改成 `0`，观察单粒子谱和 Fock 一粒子扇区谱如何变化。
5. 说明为什么这个实验不是 numerical claim。

## 这个实验不声称什么

- 它不复现论文表格。
- 它不包含相互作用、无序、温度或开放边界之外的结构。
- 它不建立热力学极限结果。
- 它不改变 `formal_status`、`source_review_status` 或 `evidence_status`。

需要带 manifest 的运行，请见[数值证据页](/formal/zh/numerics/)。
