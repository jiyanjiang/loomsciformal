---
title: 习题集 1 — 自旋、二聚体与三角形
lead: 五个问题，从代数走到谱，再走到证据边界。
kicker: C1 中文阅读版 · 习题集 1
---

## 说明

按顺序完成。第 1–3 题是纸笔推导；第 4 题使用教学实验；第 5 题要求你阅读形式化状态页，而不是计算一个数。

可以参考：

- [自旋代数](/formal/zh/condensed-matter/spin/)
- [Heisenberg 二聚体](/formal/zh/condensed-matter/heisenberg-dimer/)
- [三自旋 Heisenberg 三角形](/formal/zh/condensed-matter/three-spin-heisenberg/)

## 第 1 题 — 检查：Pauli 代数

使用

```text
sigma_x = [[0, 1], [1, 0]]
sigma_y = [[0, -i], [i, 0]]
sigma_z = [[1, 0], [0, -1]]
```

计算：

1. `sigma_x sigma_y` 和 `sigma_y sigma_x`；
2. 对易子 `[S_x, S_y]`，其中 `S_i = sigma_i / 2`；
3. 单个自旋-1/2 上的 `S^2 = S_x^2 + S_y^2 + S_z^2`。

用一句话解释：为什么这个对易子是自旋分量不确定关系的代数来源？

## 第 2 题 — 推导：二聚体谱

对

```text
H = J S_1 dot S_2
```

使用

```text
S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2
```

以及 `S_1^2 = S_2^2 = 3/4`，推导：

1. 单态上的 `E_s = -3J/4`；
2. 每个三重态上的 `E_t = +J/4`；
3. 单态-三重态能隙 `J`；
4. 三重态的简并度。

`J` 取什么符号时，单态是基态？

## 第 3 题 — 推导：对称三角形

对对称三角形

```text
H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)
```

证明

```text
H = (J/2) (S_total^2 - 9/4 I)。
```

利用四重态（`S_total = 3/2`）和双重态（`S_total = 1/2`）扇区，推导：

1. 四重态能量 `3J/4`；
2. 双重态能量 `-3J/4`；
3. 四重态-双重态能隙 `3J/2`；
4. 两个扇区的简并度。

为什么 `J > 0` 时双重态更低？

## 第 4 题 — 计算：复现谱

运行教学实验：

```bash
cd numerics
make run-spin
```

1. 记录二聚体的本征值和单态-三重态能隙。
2. 记录三角形的本征值和四重态-双重态能隙。
3. 与第 2、3 题比较。
4. 在短 Python 会话中把 `J` 改成 `-1`，说明什么变了、什么没变。
5. 解释为什么这个 lab 不是证据层中的 numerical claim。

## 第 5 题 — 阅读：`proved` 是什么意思？

打开[形式化状态页](/formal/zh/status/)，查看第一部分中的一条定理，例如二聚体定理。

回答：

1. `formal_status: proved` 是什么意思？
2. `statement_audit: passed` 是什么意思？
3. 为什么 `source_review_status` 仍是 `pending`？
4. 要达到 `evidence_status: confirmed`，当前页面还缺什么？
5. 数值谱与解析公式一致，是 Lean 证明、物理确认，还是两者都不是？

## 提示

- 第 2 题可以对单态/三重态作用 `S^2`，或直接使用本征值 `S(S+1)`。
- 第 3 题中 `S_total^2` 的本征值是 `S(S+1)`，其中 `S = 3/2` 或 `1/2`。
- 第 4 题的代码默认 `J = 1`；本征值随 `J` 线性缩放。
- 第 5 题先读[状态说明](/formal/zh/reference/)，再回答。

## 这份习题集不证明什么

这些练习检查有限维代数和一段教学代码。它们不建立热力学极限、材料参数或实验结论，也不改变任何来源审阅状态。
