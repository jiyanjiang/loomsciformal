---
title: 第三部分 — SSH 链：对称性、零模与二聚体分解
lead: 从开链到统一长度，把单粒子直觉、手征对称性、零模计数和二聚体 Fock 块接成一条有限维证据链。
kicker: C1 中文阅读版 · 第三部分
---

## 为什么从这里开始

第二部分把语言换成了费米子占据数，并完成了四格点 SSH 链的二次量子化。第三部分回到 SSH 链本身：先补上单粒子开链的直觉，再沿着有限维矩阵往下走，直到对称性、零模和局域二聚体块。

这一部分仍然只使用有限模型。链长是 `2M + 2`，其中 `M` 是有限的非负整数。所有谱都是有限矩阵的谱；所有“零模”都指某个明确写出的有限维哈密顿量的零本征空间。

```text
开链矩阵 -> 手征对称性 -> 粒子数扇区 -> 统一偶数长度链
         -> 零模计数 -> 二聚体谱 -> 局域 Fock 块 -> 算子分解
```

## 阅读顺序

### 1. SSH 开链与多体结构

1. [SSH 开链](/formal/zh/condensed-matter/ssh/)：四格点开链、手征算符 `Gamma = diag(1,-1,1,-1)`、谱关于零对称，以及 `v = 0` 的边缘零模。
2. [SSH 多体结构](/formal/zh/condensed-matter/ssh-many-body/)：二次量子化后的粒子数守恒和哈密顿量厄米性。
3. [SSH 多体手征与粒子-空穴对称](/formal/zh/condensed-matter/ssh-chiral/)：Fock 空间中的手征对合、谱配对和反幺正粒子-空穴映射。
4. [SSH 多体谱结构](/formal/zh/condensed-matter/ssh-spectrum/)：粒子数扇区如何分块，以及哪些零模是平凡的真空/满态零模。

### 2. 统一偶数长度链

5. [六格点 SSH 开链](/formal/zh/condensed-matter/ssh-six/)：在统一构造之前，先看一个具体的六格点例子。
6. [统一偶数长度 SSH 开链](/formal/zh/condensed-matter/ssh-chain/)：`2M + 2` 格点、交替跃迁 `v, w, v, w, ..., v`、统一手征对称性与边缘零模。
7. [统一多体手征与粒子-空穴对称](/formal/zh/condensed-matter/ssh-chain-chiral/)：把 `Gamma` 提升到 Fock 空间，得到 `U H_F U = -H_F` 和 `C(H_F psi) = -H_F(C psi)`。
8. [统一块谱与零模计数](/formal/zh/condensed-matter/ssh-chain-spectrum/)：粒子数块、真空/满态零模，以及 `v = 0` 时四个边缘支持的基态零模。
9. [精确单粒子零模维数](/formal/zh/condensed-matter/ssh-chain-zero-modes/)：证明 `v = 0`、`w != 0` 时每个单粒子零模只能支撑在两条边缘上，因此零模空间恰好二维。

### 3. 二聚体分解、Fock 块与可加性

10. [非零二聚体谱](/formal/zh/condensed-matter/ssh-chain-dimer-spectrum/)：`v = 0` 时每个二聚体给出本征值 `+w` 和 `-w`，连同两条边缘零模组成完整单粒子谱。
11. [Fock 二聚体谱与张量积构件](/formal/zh/condensed-matter/ssh-chain-fock-dimer/)：把二聚体的单粒子本征态提升到 Fock 空间。
12. [两粒子二聚体零模与局域 Fock 块](/formal/zh/condensed-matter/ssh-chain-fock-dimer-block/)：补上满占据二聚体态这个零模，得到局域四态块谱 `0, w, -w, 0`。
13. [全局张量积零模](/formal/zh/condensed-matter/ssh-chain-global-zero/)：每个二聚体可以空或满，边缘占据任意，给出 `2^(M+2)` 个闭二聚体零模。
14. [局域 Fock 块谱与能量可加性](/formal/zh/condensed-matter/ssh-chain-local-block/)：整理局域块的谱和能量相加。
15. [局部二聚体算子分解](/formal/zh/condensed-matter/ssh-chain-decomposition/)：把 `v = 0` 哈密顿量写成独立二聚体块之和，并说明二次量子化保持有限和。

## 学完后应能

- 写出四格点和统一 `2M + 2` 格点开链的 SSH 哈密顿量；
- 验证手征算符满足 `Gamma H Gamma = -H`，并解释谱配对；
- 区分单粒子零模、Fock 一粒子扇区零模和边缘支持的基态零模；
- 证明 `v = 0`、`w != 0` 时单粒子零模空间恰好二维；
- 推导二聚体本征值 `±w`，以及局域二聚体 Fock 块的谱 `0, w, -w, 0`；
- 说明 `2^(M+2)` 全局张量积零模家族与“完整零模空间”之间的区别；
- 准确说明 `proved`、`statement_audit: passed`、`source_review_status` 和教学实验各自意味着什么。

## 练习与代码

- [习题集 3](/formal/zh/part-3/problem-set-3/)：手征、谱配对、零模、二聚体 Fock 块与证据边界。
- [实验 3](/formal/zh/part-3/lab-3/)：用 `numerics/ssh_chain_lab/spectrum.py` 检查六格点谱、手征残差、零模计数、边缘权重和局域二聚体块。

实验 3 是教学实验，不是 numerical claim。它不产生 run manifest，也不改变 `formal_status`、`numerical_status`、`source_review_status` 或 `evidence_status`。

## 与前后部分的关系

第一部分给出自旋的有限维矩阵语言；第二部分给出占据数、CAR 和二次量子化；第三部分把这些工具用在一个完整的 SSH 链族上，得到手征对称性、零模计数和二聚体块的明确边界。

这一部分结束时仍然没有证明所有全局乘积态的张量积分解和全局能量可加性；这些是后续形式化目标，不能把局域块和算子分解写成已经完成的全局定理。

## 边界

- 只讨论开边界、有限链长 `2M + 2`；不取热力学极限。
- 手征对称性和谱配对不推出体-边对应或绕数。
- `v = 0` 的边缘零模是有限矩阵陈述；四格点例子在 `v` 和 `w` 都非零时没有零模。
- `2^(M+2)` 是已证明的闭二聚体零模家族大小，不是对完整 Fock 零模空间的声称。
- 局域二聚体块谱和算子分解不等于全局乘积态定理。
- 这些机制来源的 `source_review_status` 仍为 `pending`；`proved` 不是 `confirmed`，`statement_audit: passed` 不是物理确认。
- 实验 3 的数值输出只检查模型内代数关系，不是材料参数或实验结论。
