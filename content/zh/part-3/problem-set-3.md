---
title: 习题集 3 — SSH 链、对称性、零模与二聚体分解
lead: 从四格点开链走到统一长度链，再把零模和局域 Fock 块算清楚。
kicker: C1 中文阅读版 · 习题集 3
---

## 说明

第 1–3 题是纸笔推导；第 4 题使用教学实验；第 5 题阅读形式化与来源状态，不做数值计算。

可以参考：

- [SSH 开链](/formal/zh/condensed-matter/ssh/)
- [统一偶数长度 SSH 开链](/formal/zh/condensed-matter/ssh-chain/)
- [精确单粒子零模维数](/formal/zh/condensed-matter/ssh-chain-zero-modes/)
- [非零二聚体谱](/formal/zh/condensed-matter/ssh-chain-dimer-spectrum/)
- [两粒子二聚体零模与局域 Fock 块](/formal/zh/condensed-matter/ssh-chain-fock-dimer-block/)
- [局部二聚体算子分解](/formal/zh/condensed-matter/ssh-chain-decomposition/)

## 第 1 题 — 检查：四格点 SSH 链的手征与零模

四格点开链的哈密顿量为

```text
H(v,w) =
[[0, v, 0, 0],
 [v, 0, w, 0],
 [0, w, 0, v],
 [0, 0, v, 0]]
```

手征算符是 `Gamma = diag(1, -1, 1, -1)`。

1. 验证 `Gamma H(v,w) Gamma = -H(v,w)`。
2. 说明如果 `H psi = E psi`，那么 `H (Gamma psi) = -E (Gamma psi)`。
3. 取 `v = 0`、`w != 0`：写出 `H(0,w)`，指出两个边缘零模。
4. 取 `v != 0` 且 `w != 0`：说明为什么唯一的零模是零向量。
5. 为什么 `v = 0` 和 `w = 0` 对这个开链并不对称？

## 第 2 题 — 推导：统一链的 `v = 0` 单粒子谱

统一偶数长度开链有 `2M + 2` 个格点，编号 `0, 1, ..., 2M + 1`，跃迁依次为

```text
v, w, v, w, ..., v。
```

取 `v = 0`、`w != 0`。

1. 写出非边缘格点组成的二聚体对 `(2m+1, 2m+2)`，其中 `m = 0, ..., M-1`。
2. 写出每个二聚体块的 `2 x 2` 矩阵。
3. 求对称组合 `|2m+1> + |2m+2>` 和反对称组合
   `|2m+1> - |2m+2>` 的本征值。
4. 连同两条边缘零模，写出完整单粒子谱，并数一数零模个数。
5. 对 `M = 2`（六格点）写出显式谱。

## 第 3 题 — 推导：单粒子与 Fock 一粒子零模空间

仍取 `v = 0`、`w != 0`。

1. 证明任意单粒子零模 `psi` 在每个二聚体分量上必须满足
   `psi(2m+1) = psi(2m+2) = 0`。
2. 推出单粒子零模空间恰好是 `span{|0>, |2M+1>}`，维数为 2。
3. 利用一粒子嵌入 `iota(psi) = sum_i psi_i |{i}>`，说明 Fock 一粒子扇区的零模空间也恰好二维。
4. 对 `M = 2`，写出局域二聚体 Fock 块谱。它为什么是 `0, w, -w, 0`，而不是四重简并？
5. 解释 `2^(M+2)` 全局闭二聚体零模家族和“完整 Fock 零模空间”之间的区别。

## 第 4 题 — 计算：运行 SSH 教学实验

运行教学实验：

```bash
cd numerics
make run-ssh-lab
```

记录 `M = 2, v = 0, w = 1` 情形下的：

1. 六格点单粒子本征值；
2. 手征残差 `Gamma H Gamma + H`；
3. 零模个数和零模的最大边缘权重；
4. 与解析 `v = 0` 谱的最大误差；
5. 局域二聚体 Fock 块的四个本征值；
6. `v = 0.25` 时的零模个数。

解释为什么 `v = 0.25` 时零模消失，以及为什么这个实验不是 evidence 层的 numerical claim。

## 第 5 题 — 阅读：形式化、来源审阅与未完成边界

打开[形式化状态页](/formal/zh/status/)，查看 `cm-ssh-chain-zero-modes` 或 `cm-ssh-chain-fock-dimer-block` 中的一条定理。

回答：

1. `formal_status: proved` 是什么意思？
2. `statement_audit: passed` 是什么意思？
3. 为什么这些 SSH 机制来源的 `source_review_status` 仍是 `pending`？
4. `2^(M+2)` 零模家族是完整 Fock 零模空间吗？为什么？
5. 局域二聚体块和 Fock 算子分解已经证明，为什么还不能声称“所有全局乘积态的张量积分解和能量可加性”已经证明？
6. 如果要声称“这条有限链具有体-边对应”或“存在某种材料中的拓扑相”，还缺什么？

## 提示

- 四格点链的两端是 `v` 键，因此 `v = 0` 让边缘格点孤立。
- 对统一链，`H(0,w)` 只在二聚体内部非零；每个二聚体块是 `[[0,w],[w,0]]`。
- 单粒子零模的“恰好二维”用到 `w != 0`；不能忽略这个条件。
- 局域二聚体 Fock 块的两个零模分别是空态和满占据态。
- 教学实验只检查有限矩阵，不产生 run manifest，也不改变状态轴。

## 这份习题集不证明什么

这些练习检查有限维 SSH 矩阵、手征对称性、零模计数和局域 Fock 块。它们不建立热力学极限、绕数、体-边对应、材料参数或实验结论，也不把 `source_review_status` 从 `pending` 改为 `reviewed`。
