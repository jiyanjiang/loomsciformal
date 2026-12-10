# FormalGen 调研：arXiv:2611.41809

日期：2026-12-10  
文献：Lee Marom, Markus J. Buehler  
标题：*FormalGen: Agentic formalization and verification of physical mechanisms for compositional design*  
arXiv：https://arxiv.org/abs/2611.41809  
代码：https://github.com/lamm-mit/FormalGen  
分类：cs.AI；cond-mat.mtrl-sci；cs.LO

---

## 1. 一句话结论

这篇论文不是磁学论文，但它给出了一个和我们高度相关的**方法论原型**：

> 把文献中的物理机制写成“带类型和定义域的映射”，用 Lean 检查每一步是否把输出送进下一步的合法输入，再让 agent 在已验证的机制上做组合、变异和数值测试。

它验证了我们当前的方向：**先做有限维、代数化、可检查的经典结果，再做组合式知识库**。  
它同时也提醒我们：**Lean 证明只是三层验证中的一层，不能替代源文献审阅和物理测试。**

---

## 2. 它做了什么

FormalGen 是一个多 agent 框架，流程四步：

```text
corpus → compose → discover → test
          ↑          ↓
        verify ←─────┘
```

### corpus

从两个语料库中选论文：

- 生物启发结构：1,362 篇；
- 刺激响应材料与力学：863 篇。

agent 读 PDF，用 `pdftotext -layout` 做带页码的引文定位。

### compose

把论文中的物理机制写成范畴论式的组合：

- 对象：带类型、单位、允许取值域 `D_X` 的接口；
- 映射：物理定律 `f : (X, D_X) → (Y, D_Y)`；
- 组合：前一个映射的输出必须落在后一个映射的定义域内；
- 交换图：两条路径应当给出相同结果时，写成 `g ∘ f = h ∘ k`。

核心检查不是“公式看起来对”，而是：

```text
f(D_X) ⊆ D_Y
```

以及组合后的定义域保持。

### discover

用类似遗传算法的操作修改已验证模型：

- addition：加一个分支；
- substitution：替换一个定律；
- crossover：把一个子图转移到另一个模型。

每次修改后重新做源审阅 + Lean 验证 + 数值测试。

### test

用有限元或 JAX 做数值测试，结果可以回到下一轮。

### verify

Lean 4.12.0 + mathlib。  
证明失败时，proof-repair agent 只能改证明，不能改定义、假设或定理陈述。  
证书要求：

- Lean 编译成功；
- 无 `sorryAx`；
- 只允许标准公理；
- 源记录、模型、证明文件用 SHA-256 绑定。

---

## 3. 关键结果

### 组合搜索

- 32 个机制，295 个对象；
- 100 个通过验证的连接；
- 比纯知识图谱排序少看 **97%** 的候选；
- 找到第 100 个已验证连接的平均排名：455，对比 15,166。

这说明：

> 类型、单位、定义域这些“接口信息”比“概念相似”更有筛选力。

### 证明复用

机制数从 8 增到 32：

- 单个定律证明：约 4 倍；
- 两机制链：约 27 倍；
- 32 个机制时：
  - 234 个单定律证明；
  - 4,766 个两机制链；
  - 14,872 个三机制链；
  - 40,015 个四机制链；
  - 59,653 个链可由已有证明直接组装，无需重新搜索。

这是论文最重要的产品启示：

> **每证明一个局部定律，不只是多了一个定理，而是让以后所有可组合路径都变便宜。**

### 向日葵 + 竹子

- 11 个映射；
- 246 个定理；
- 预测弯曲刚度提高 2.46 倍；
- 有限元得到 2.45 倍；
- 整体模型得到 2.447 倍。

这不是“Lean 证明了材料性能”，而是：

```text
文献机制
→ 形式化组合
→ 数值预测
→ 有限元测试
→ 仍需实验验证
```

### 故障检测

30 个故障变体：

- 纯连接图检查：漏掉全部；
- 量纲检查：抓到 5 个；
- 保留定律 + 定义域检查：抓到 28 个。

说明“图连接”远不够，**定义域和保留定律才是关键检查**。

---

## 4. 它的边界

论文自己也承认：

- Lean 只覆盖支持的代数模型和有限维动力系统；
- 连续介质、有限元、实验是分开的；
- 源审阅由 agent/人完成，Lean 不判断物理诠释；
- 只做了一个接受设计的有限元测试，没有实验制造与测量；
- 自动发现的质量还需要独立设计任务评估；
- 用了 gpt-6-astra，复现依赖模型和提示记录。

所以不能把这篇论文读成：

> “AI 已经能自动发现物理定律。”

更准确的读法是：

> “AI 可以把文献机制整理成可组合、可检查的结构，并让证明和数值测试成为设计循环的一部分。”

---

## 5. 对 LoomSci Formal 的启示

### 5.1 从“章节”升级为“机制卡”

我们现在的第一章是讲义式章节。  
FormalGen 提示我们：每章还应该是一张可组合的机制卡。

建议每个机制至少记录：

```text
mechanism_id
title
representation
objects/interfaces
parameters
domain conditions
laws/maps
outputs
source_refs
lean file / theorem
formal_status
statement_audit
numerical_status
evidence_status
composition_edges
hashes
```

这和我们的“教科书 + Lean 资产”定位一致，但更强：

> 章节不是文章，而是**可复用的物理组件**。

### 5.2 增加“定义域保持”这一层

我们已经有：

```text
formal_status
evidence_status
```

还需要：

```text
interface_status
domain_status
composition_status
```

因为很多物理错误不是公式错，而是：

- 单位不对；
- 输入量不是同一个物理量；
- 输出不在下一个定律的适用范围内；
- 近似条件被悄悄丢掉；
- 有限模型被外推到热力学极限。

这正是 `f(D_X) ⊆ D_Y` 要解决的问题。

### 5.3 证明复用应成为核心指标

FormalGen 的 27 倍链增长说明：

> 不要按“章节数”衡量进度，要按“可复用接口 + 被复用证明”衡量。

我们的第一批目标应该刻意选择可复用性高的：

```text
SpinHalf
→ TwoSpin
→ HeisenbergDimer
→ Singlet/Triplet decomposition
```

以及：

```text
FiniteChain
→ Ising1D
→ SSH
→ Kitaev
```

第一批共享的 Lean 资产：

- `Matrix (Fin 2) (Fin 2) ℂ`；
- `S² = 3/4`；
- `S_total = S₁ + S₂`；
- `S² = S₁² + S₂² + 2 S₁·S₂`；
- 单态/三重态投影；
- 有限链的 `Fin N → Fin 2` 表示。

这些定义一旦稳定，后面的章节会大量复用。

### 5.4 先不要上范畴论和字符串图

FormalGen 用范畴论是合理的，因为它的核心是“机制组合”。  
但我们第一版不需要：

- 完整范畴论库；
- 字符串图 UI；
- 自动 mutation；
- 58,000 条链的注册表。

先做：

```text
Lean structure + 类型化接口 + 定义域谓词 + 组合引理
```

等有 3–5 个真实可组合章节后，再考虑把接口抽成 category。

### 5.5 三层状态必须分开

FormalGen 实际上有三层：

```text
source review
Lean kernel
numerical / experimental test
```

对应到我们：

```text
source_review_status
formal_status
numerical_status
evidence_status
```

规则：

- Lean 通过 ≠ 文献解释正确；
- 数值吻合 ≠ 定理陈述正确；
- 定理正确 ≠ 材料已确认；
- 任何一层都不能自动提升另一层。

### 5.6 agent 工作流可以借鉴，但不能自动批准

FormalGen 的 proof-repair 只改证明，不改陈述。  
这是我们应当直接采用的硬约束：

> agent 可以补 lemma、改证明、跑测试；  
> 不能改定理陈述、假设、定义域或来源。

我们的 agent 流程应是：

```text
source extraction
→ mechanism card
→ statement audit (human)
→ Lean statement
→ proof search / repair
→ kernel audit
→ numerical check (optional)
→ human review
```

### 5.7 评估指标

不要做排行榜。内部用：

- `statement_coverage`：有审计陈述的章节比例；
- `proof_reuse`：被后续定理引用的 lemma 数；
- `composition_edges`：已验证的机制连接数；
- `source_coverage`：每个定律有来源的比例；
- `status_consistency`：状态不一致的条目数；
- `broken_links`：节点/Lean/来源断链数。

### 5.8 对 UI 的启示

每个章节页可增加“机制卡”区块：

```text
输入 / 输出
适用域
关键假设
可组合的下一章
被哪些章节复用
Lean 文件
源文献
```

这不是装饰，而是让人和 agent 都能一眼判断：

> 这个定理能不能用在下一个模型里？

### 5.9 对节点库的启示

我们已有的 8 个材料节点可以逐步挂上：

- 形式化机制卡；
- 输入/输出；
- 组合边；
- formal_status；
- source review；
- numerical/evidence status。

但不要为了“图好看”新增假节点。  
先把真实章节的接口写清楚，再画图。

### 5.10 这篇论文不替我们做什么

它不提供：

- 磁学/凝聚态的具体形式化；
- 量子自旋的 Lean 库；
- 有限温/热力学极限；
- FQH/CFT 的路径；
- 实验验证。

它提供的是：

> **组合式形式化的工作流、接口纪律、证明复用和三层验证。**

---

## 6. 建议的第一轮改造

在现有 `loomsciformal` 上，不改物理内容，只加结构：

1. 给 `cm-spin` 增加 `mechanism` 元数据：
   - `objects`：`SpinHalfState`、`TwoSpinState`；
   - `params`：`hbar=1`；
   - `conditions`：有限维、复矩阵、标准基；
   - `maps`：`pauli`、`spinOps`、`totalSpin`、`singletTriplet`；
   - `outputs`：谱、本征态、单态/三重态。
2. 增加 `domain` 字段：
   - 每个定理写明输入域和输出域；
   - 例如 `S²` 定理的输出域是 `{3/4}`；
   - 两自旋定理的输入域是 `C² ⊗ C²`。
3. 增加 `composition_edges`：
   - `cm-spin → cm-heisenberg-dimer`；
   - `cm-spin → cm-two-spin`；
   - 先只记录真实存在的依赖。
4. 增加 `source_review_status`：
   - 每条定律对应哪个教材/论文；
   - 是否已人工核对。
5. 增加 `numerical_status`：
   - 暂为 `not_run`；
   - 以后可加有限维数值对角化检查。
6. 增加 `sha256`：
   - 源文本、机制卡、Lean 文件、证书各一份哈希。
7. 生成 `data/en/mechanisms.json`：
   - 给 agent 的机制索引；
   - 不混入中文；
   - 不替代章节正文。

---

## 7. 不建议现在做的事

- 不做完整范畴论库；
- 不做字符串图编辑器；
- 不做自动 mutation / 自动发现；
- 不做 32 个机制；
- 不做跨领域大规模注册表；
- 不把 Lean 证明当作物理确认；
- 不把 agent 的 source review 当作最终审阅；
- 不做排行榜或市场。

---

## 8. 结论

FormalGen 对我们最大的启示不是“用 Lean 做材料设计”，而是：

> **把物理知识写成可组合的接口，把定义域保持写成定理，把证明复用当作复利。**

这和 LoomSci Formal 的路线一致，但比我们原来的“章节 + Lean”多了一层：

```text
章节
→ 机制卡
→ 类型化接口
→ 定义域保持
→ 可组合注册表
→ 证明复用
```

第一版仍然只做 `cm-spin`。  
但 `cm-spin` 不应该只是“讲自旋代数”，它应该成为后面二聚体、Ising、SSH、Kitaev 都能复用的第一个机制组件。
