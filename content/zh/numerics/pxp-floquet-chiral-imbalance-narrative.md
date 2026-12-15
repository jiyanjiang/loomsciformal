## 复现简报（部分 R3a）

**核心主张。** 对周期边界 PXP 链（$L=32$），在 $\\lambda=1$、$\\omega_D=0.1$ 的二段方波驱动下，取平移动量 $k_1=0$、空间反演 $I=+1$ 扇区，约束扇区维度为 $D=77436$，手征不平衡为 $\\nu_0=342$、$\\nu_\\pi=0$；圆 BDI 鞍点能隙为 $\\theta_0^{\\mathrm{BDI}}=0.008807$。论文报告的数值最小正准能隙 $\\theta_0^{\\mathrm{data}}=0.008952$ 在本轮尚未独立解析出来。

**为什么重要。** 这是 Floquet 多体系统中手征对称性与受保护零模的一个有限、可判定的基准：精确整数 $D,\\nu_0,\\nu_\\pi$ 可由对称基直接验证，BDI 能隙由一个闭式给出；数值最小正准能隙则需要解析稠密手征块边缘谱，是更有挑战的部分。

**主要证据。** 论文式 (28)-(30) 定义 PXP 哈密顿量与二段方波驱动，式 (31) 给出 Floquet BDI 手征算符；Fig. 1(c) 与 Sec. III A 报告该扇区的 $D$、$\\nu_0$、$\\nu_\\pi$ 与 $\\theta_0^{\\mathrm{data}}$。

**本页复现了什么（部分）。** 代码 `numerics/pxp_floquet/` 构造无相邻向上自旋的约束希尔伯特空间，按平移轨道与反演宇称投影到 $k_1=0,I=+1$ 扇区，得到精确的 $D$ 与 $\\nu_0$；构造稀疏 $H(\\lambda)$ 并检查 Hermiticity；用闭式计算 $\\theta_0^{\\mathrm{BDI}}$。本轮没有把 $\\theta_0^{\\mathrm{data}}$ 作为已复现值。

**论证逻辑。** 首先在约束自旋基中验证 $D=77436$ 和 $\\operatorname{Tr}(C_s)=\\nu_0=342$；然后用 $T\\to0$ 极限（$U_F\\to1$）得到 $\\nu_\\pi=0$；再用 $\\theta_0^{\\mathrm{BDI}}=2\\arcsin((|\\nu_0|-1)/(D-1))$ 得到闭式能隙。数值最小正准能隙需要解析 $D/2=38547$ 维稠密手征块谱；矩阵自由 Lanczos 在局部资源下未收敛，因此不报告数值结果。

## 结果

```text
D          = 77436
nu0        = 342
nu_pi      = 0
theta0_BDI = 0.008807415
H Hermiticity error = $1.78\times10^{-15}$
```

论文报告的目标值：

```text
theta0_data (paper) = 0.008952
```

## 可靠性

精确计数 $D,\\nu_0$ 与论文一致；$\\theta_0^{\\mathrm{BDI}}$ 的闭式值与论文四舍五入目标相差 $4.15\\times10^{-7}$；稀疏扇区哈密顿量 Hermiticity 误差为 $1.78\times10^{-15}$。数值最小正准能隙没有在本轮独立复现，因此本页把它列为未完成目标，而不是报告一个收敛不足的近似值。

## 知识库处置决定

K1 先创建了四张标准知识卡（Floquet 幺正与准能区、PXP 约束希尔伯特空间、BDI 手征对称性与谱配对、Floquet 手征不平衡），随后 gate 由 `defer_for_base` 转为 `footnote` 候选。R3a 只完成了精确扇区计数与闭式 BDI 能隙的部分复现，因此按部分/脚注级记录，`reproduction_status: partial`，不提升为物理确认，也不改变 `evidence_status: open`。

## 本页不声称什么

本页不声称已复现论文的数值最小正准能隙 $\\theta_0^{\\mathrm{data}}$，也不复现完整随机矩阵密度公式、能级间距统计、其他模型或热力学极限。数值一致不是 Lean 证明，也不是物理确认。

## 代码与复现

代码在 `numerics/pxp_floquet/`。run manifest 记录代码 commit、环境、参数、输出哈希和验证结果。目标来源已由 Agent Alice 审阅，审阅记录保存在 `reports/source_review/roy-2026-floquet/`。
