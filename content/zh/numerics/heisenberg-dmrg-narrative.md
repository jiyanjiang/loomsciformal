## 我们计算了什么

对各向同性最近邻交换 $J=1$ 的开边界自旋-1/2 Heisenberg 链，用有限系统 DMRG 计算 $N=6,8,10$ 的基态能量。对 $N=10$ 使用两个 bond dimension：$\chi=16$ 和 $32$，检查稳定性。

## 为什么重要

Heisenberg 链是典型的相互作用量子磁体。DMRG 结果只有与独立方法对照才有意义。这些小系统可以精确对角化，因此这个试点可以直接比较 DMRG 与 ED。

## 怎么看图

左图比较不同 $N$ 下的 DMRG 与精确能量。右图显示 $N=10$ 时绝对能量误差随 bond dimension 的变化。误差应随 $\chi$ 增大而下降；如果不下降，说明 DMRG 设置或模型有问题。

## 检查了什么

- DMRG 能量与精确对角化对照；
- 变分下界；
- truncation error；
- $N=10$ 的 bond-dimension 稳定性；
- run 环境和输出哈希。

## 本页不声称什么

这是有限尺寸基准，不是热力学极限结果。它不建立相、中心荷或连续极限。DMRG 一致是数值证据，不是 Lean 证明，也不是经过来源审阅的论文图复现。

## 代码与复现

代码在 `numerics/heisenberg_dmrg/`。run manifest 记录 TeNPy、SciPy、NumPy 版本、代码 commit、truncation error 和输出哈希。页面给出精确命令。
