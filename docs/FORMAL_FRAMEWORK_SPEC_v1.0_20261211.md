# LoomSci Formal Framework Specification v1.0

版本：v1.0  
日期：2026-12-11  
状态：框架已冻结（v1.0）  
适用：当前章节及后续章节  
规范路径：`/formal/`

---

## 0. 决策摘要

这一版确定以下框架，不再为每个新章节重新讨论：

1. **英文是 canonical 正文与 agent 数据源。**
2. **中文 C1 是人类阅读层，不另造 theorem ID。**
3. **不建立独立的机器页面**，例如 `/formal/agent/`。
4. **机器入口是文件，不是页面**：
   - `/formal/llms.txt`
   - `/formal/data/en/**`
5. **人类页面负责解释；机器文件负责契约。**
6. **人类页面默认是阅读模式，形式化细节按需展开。**
7. **长 Lean 声明列表使用卡片内横向滚动，不允许撑破页面。**
8. **LaTeX 使用 MathJax 渲染；agent JSON 保留原始 LaTeX 文本。**
9. **`proved` 不等于 `confirmed`；状态轴必须分开。**
10. **框架步骤完成前，不新增章节。**

---

## 1. 目标与非目标

### 1.1 目标

LoomSci Formal 是一个：

- 人类可读的凝聚态与磁学形式化讲义；
- agent 可读的形式化知识库；
- 可审计的 theorem → Lean 声明映射；
- 可逐步扩展的中英双语内容系统。

### 1.2 非目标

当前版本不做：

- 热力学极限；
- 连续场论；
- 完整二次量子化基础设施；
- 自动证明搜索；
- 把 Lean 证明等同于物理确认；
- 为机器单独维护一套 HTML 页面。

---

## 2. 三层受众

### 2.1 人类读者

需要：

- 中文正文；
- 物理图像；
- 关键公式；
- 定理的自然语言陈述；
- 证明思路；
- 习题与参考答案；
- 可以隐藏形式化细节。

主要入口：

```text
/formal/zh/
```

### 2.2 Agent

需要：

- 稳定的 machine contract；
- 结构化 theorem ID；
- formal status；
- Lean 声明映射；
- canonical Markdown；
- 低噪音、低 token 的读取路径。

主要入口：

```text
/formal/llms.txt
/formal/data/en/index.json
/formal/data/en/theorems.json
/formal/data/en/mechanisms.json
/formal/data/en/condensed-matter/<slug>.json
/formal/data/en/condensed-matter/<slug>.md
```

### 2.3 形式化审阅者

需要：

- theorem ID；
- assumptions；
- Lean declaration；
- 公理审计；
- source review / evidence 状态；
- 可下载的 Lean artifact。

入口：

```text
/formal/zh/status/
/formal/zh/mechanisms/
/formal/artifacts/loomsciformal-lean-<version>.tar.gz
```

---

## 3. 核心原则

### 3.1 单一来源

```text
content/en/                canonical 正文
content/zh/                C1 中文 overlay
data/en/                   由英文正文生成
scripts/build_public.py    生成公开站点
```

不允许：

- 手工维护第二份 `data/en`；
- 在中文页面创造新的 theorem ID；
- 在 HTML 中手工修改 formal status；
- 让页面文本与 Lean 映射脱钩。

### 3.2 不建立机器页面

不建立：

```text
/formal/agent/
/formal/machine/
/formal/for-llm/
```

机器不需要另一套 HTML。  
机器需要的是稳定文件入口和明确阅读顺序。

### 3.3 人类页面明确指向机器文件

每个 C1 页面都应包含一个轻量 Agent 提示条，明确告诉 agent：

```text
先读 /formal/llms.txt
结构化数据在 /formal/data/en/
HTML 仅供人类叙事
formal_status 以 JSON 为准
```

### 3.4 状态分离

以下状态不可互相替代：

```text
formal_status
statement_audit
source_review_status
numerical_status
composition_status
evidence_status
```

页面必须避免把 `proved` 呈现为 `confirmed`。

---

## 4. 信息架构与 URL

```text
/formal/
  语言中继；人类入口

/formal/zh/
  C1 中文人类版首页

/formal/zh/condensed-matter/
  中文章节目录

/formal/zh/condensed-matter/<slug>/
  中文章节页

/formal/zh/status/
  中文形式化状态总览

/formal/zh/mechanisms/
  中文机制卡

/formal/zh/reference/
  中文状态与阅读说明

/formal/preview/
  临时 English human preview
  E1 完成后可下线

/formal/data/en/**
  agent canonical data

/formal/llms.txt
  agent 唯一入口说明

/formal/artifacts/
  可选 Lean 源码包
```

### 4.1 索引策略

当前阶段：

```text
noindex,nofollow
```

正式索引条件：

- E1 英文人类版完成；
- source review 完成；
- 人工签字通过；
- 首页导航明确加入 `/formal/`。

在此之前，URL 可直接分享，但不进入搜索引擎和主站导航。

---

## 5. 人类阅读层

### 5.1 页面类型

```text
首页
章节目录
章节页
状态页
机制卡页
参考页
```

### 5.2 阅读模式与形式化模式

章节页必须支持两种视图：

```text
阅读模式 (reading)
形式化模式 (formal)
```

默认：**阅读模式**。

阅读模式显示：

- 本章导语；
- 物理图像；
- 关键公式；
- 定理的自然语言陈述；
- 证明思路；
- 习题与参考答案；
- 常见误解。

阅读模式隐藏：

- theorem ID；
- Lean declaration；
- assumptions 折叠区；
- source review / numerical / evidence 细节；
- 机制字段。

阅读模式保留一个入口：

```text
查看形式化细节 →
```

形式化模式显示：

- theorem ID；
- formal status；
- statement audit；
- Lean 声明；
- assumptions；
- source review；
- 机制与组合边。

### 5.3 章节页固定结构

```text
面包屑 / 模式切换
本章导语
阅读提示 / Agent 提示条
正文 sections
定义
定理
证明思路
形式化说明
习题
参考答案
常见误解
参考文献
相关节点
下一章
```

### 5.4 MathJax

所有 Formal 页面加载 MathJax 3.2.2。

支持：

```text
$...$        行内公式
$$...$$      行间公式
\(...\)      行内公式
\[...\]      行间公式
```

规则：

- `code` / `pre` 不参与 MathJax 渲染；
- C1 正文使用 LaTeX；
- agent JSON 保留原始 LaTeX；
- 不把公式转成图片。

### 5.5 长 Lean 声明

Lean 声明不得作为无空格 inline 文本塞进卡片。

固定规则：

- 每条声明是独立 chip；
- 容器 `max-width: 100%`；
- 超出时容器内部横向滚动；
- 触屏可左右滑动；
- 超过 3 条时显示“左右滑动查看全部”；
- 页面本身不得出现横向溢出。

---

## 6. Agent 契约

### 6.1 唯一入口

```text
/formal/llms.txt
```

`llms.txt` 必须明确写出阅读顺序、文件角色和禁止推断。

### 6.2 推荐阅读顺序

```text
1. /formal/llms.txt
2. /formal/data/en/index.json
3. /formal/data/en/theorems.json
4. /formal/data/en/mechanisms.json
5. /formal/data/en/condensed-matter/<slug>.json
6. /formal/data/en/condensed-matter/<slug>.md
7. HTML only for human narrative context
```

### 6.3 机器文件职责

| 文件 | 职责 |
|---|---|
| `llms.txt` | agent 入口与阅读顺序 |
| `index.json` | 章节索引 |
| `theorems.json` | theorem ID、状态、Lean 文件 |
| `mechanisms.json` | 机制、定律、Lean 声明 |
| `condensed-matter/<slug>.json` | 单章结构化数据 |
| `condensed-matter/<slug>.md` | canonical 英文正文 |
| `build-info.json` | 版本、内容日期、公理列表 |

### 6.4 HTML 中的机器提示

每个 C1 页面 `<head>` 应包含：

```html
<link rel="alternate" type="text/plain" href="/formal/llms.txt">
<link rel="alternate" type="application/json"
      href="/formal/data/en/index.json">
<meta name="loomsci-agent-entry" content="/formal/llms.txt">
```

页面正文中应包含：

```html
<div class="formal-agent-strip" data-agent-entry="/formal/llms.txt">
  Agent: 先读 /formal/llms.txt · JSON: index / theorems / mechanisms
</div>
```

### 6.5 禁止事项

Agent 不应：

- 从颜色、pill、布局推断 formal status；
- 从 HTML 文本自行构造 theorem ID；
- 把 `proved` 当作 `confirmed`；
- 把机制卡展示顺序当作依赖顺序。

---

## 7. 数据与状态

### 7.1 数据流

```text
content/en/*.md
  → scripts/build.py
  → data/en/*.json
  → scripts/build_public.py
  → /formal/zh/  +  /formal/data/en/
```

### 7.2 中文 overlay

C1 不复制英文结构，只提供按 ID 的翻译覆盖：

```text
content/zh/condensed-matter/<slug>.zh.json
```

覆盖字段：

```text
title
subtitle
part_title
lead
section_titles
sections
definitions
theorems
theorem_assumptions
exercises
answers
mechanism_title
mechanism_conditions
mechanism_object_domains
```

未覆盖字段回退英文 canonical。

### 7.3 状态显示

阅读模式可以只显示：

```text
已证明 / 待审阅
```

形式化模式必须显示完整状态轴和 Lean 映射。

---

## 8. 构建与验证

### 8.1 固定命令

```bash
scripts/verify.sh
```

执行：

```text
python3 scripts/build.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/check_lean.py
python3 scripts/build_public.py --out dist/formal
```

### 8.2 硬规则

- 不运行 `lake clean`；
- 不源码编译 Mathlib；
- 只使用已缓存 Mathlib；
- `updated_at` 由内容日期决定，不使用当天日期；
- 构建必须可重复；
- 生成站点不得产生无意义 git diff。

### 8.3 验证范围

- theorem ID 唯一；
- mechanism law 与 theorem 一致；
- Lean 声明存在；
- 公理只允许 `propext`、`Classical.choice`、`Quot.sound`；
- agent data 无 CJK；
- 中文 overlay 覆盖全部 section / definition / theorem / exercise / answer；
- 公开站点内部链接可解析；
- 移动端页面 `scrollWidth == innerWidth`。

---

## 9. 发布流程

```text
1. scripts/verify.sh
2. python3 scripts/build_public.py --out ../loomsci_com/formal
3. 本地静态服务器预览
4. 移动/桌面检查
5. git commit
6. git push
7. 验证 live 200
```

发布只修改：

```text
loomsci_com/formal/
```

不修改主站其他页面，直到正式索引阶段。

---

## 10. 实施步骤

### Step 1：Agent 提示条与 `llms.txt` 契约

- 所有 C1 页面加 `formal-agent-strip`；
- `<head>` 加 alternate links；
- 重写 `llms.txt`；
- 增加 agent contract 测试。

验收：

- 页面可见 Agent 入口；
- `llms.txt` 给出阅读顺序；
- 无新增机器页面。

### Step 2：C1 阅读模式原型（只做 `spin`）

- 加 `阅读 / 形式化` 切换；
- 默认阅读模式；
- 隐藏 theorem ID / Lean / 审计细节；
- 保留“查看形式化细节”；
- 长 Lean 列表保持横向滚动。

验收：

- 手机上页面不横向溢出；
- 阅读模式无 Lean 列表；
- 切换后完整形式化信息可查。

### Step 3：推广到 `heisenberg-dimer`

- 复用 Step 2；
- 不新增第二套中文正文。

### Step 4：最终 QA 与发布

- 390 / 768 / 1200 宽度检查；
- 内部链接检查；
- MathJax 渲染检查；
- agent 入口检查；
- live 200 检查。

### Step 5：框架完成后

才进入下一章：

```text
cm-three-spin-heisenberg
```

---

## 11. 验收标准

框架完成必须满足：

```text
人类：
- C1 页面可读；
- 默认阅读模式；
- 可按需展开形式化细节；
- 手机无横向溢出；
- LaTeX 正常渲染。

Agent：
- llms.txt 可读；
- 4 个核心 JSON 入口可读；
- HTML 中明确指向 llms.txt；
- 不依赖机器专页。

工程：
- verify.sh 通过；
- 12+ tests 通过；
- 当前 21 章 / 80 个定理编号 / 104 个 Lean 声明；
- 3 条标准公理；
- 站内链接 0 broken；
- build-info.json 存在；
- live 200。
```

---

## 12. 冻结说明

本规范一旦确认：

- 不再讨论“是否要机器页面”；
- 不再为每章单独设计 URL；
- 不再让 Lean 列表撑破卡片；
- 不再让中文版产生独立 theorem ID；
- 不再把 `proved` 写成 `confirmed`；
- 新章节只复用本规范。

---

## 13. 一句话

> **人类看页面，机器读文件；页面负责解释，文件负责契约；同一份 canonical 数据同时驱动两者。**

---

## 14. 实施状态（2026-12-11）

框架步骤 1–4 已完成：

- [x] Agent 提示条与 `<head>` alternate links；
- [x] `llms.txt` agent contract；
- [x] `spin` 阅读 / 形式化模式；
- [x] `heisenberg-dimer` 阅读 / 形式化模式；
- [x] 390 / 768 / 1200 宽度无页面横向溢出；
- [x] MathJax 公式渲染；
- [x] 长 Lean 列表卡片内横向滚动；
- [x] 公开站点已更新。

Live entry:

```text
https://www.loomsci.com/formal/
https://www.loomsci.com/formal/zh/
https://www.loomsci.com/formal/llms.txt
```

- [x] Phase 3a：`cm-three-spin-heisenberg` 对称三自旋三角形。
- [x] Phase 3b：`cm-ssh` 四格点 SSH 开链。
- [x] Layer B：`cm-fock-car` 两模 Fock 空间与 CAR。
- [x] Layer B2：`cm-fock-n` 任意 N 模 Fock 空间与 CAR。
- [x] Layer B3：`cm-ssh-second-quantized` 四格点 SSH 二次量子化与边缘零模提升。
- [x] Layer B4：`cm-ssh-many-body` 粒子数守恒与 Fock 空间 Hermiticity。
- [x] Layer B5：`cm-ssh-chiral` 多体手征与粒子-空穴对称。
- [x] Layer B6：`cm-ssh-spectrum` 多体谱块结构、扇区维数与基本零模。
- [x] Layer B7：`cm-ssh-six` 六格点 SSH 有限链扩展。
- [x] Layer B8：`cm-ssh-chain` 统一偶数长度 SSH 开链。
- [x] Layer B9：`cm-ssh-chain-chiral` 统一多体手征/粒子-空穴对称。
- [x] Layer B10：`cm-ssh-chain-spectrum` 统一块谱与零模计数。
- [x] Layer B11：`cm-ssh-chain-zero-modes` 精确一粒子零模维数。
- [x] Layer B12：`cm-ssh-chain-dimer-spectrum` 非零二聚体谱。
- [x] Layer B13：`cm-ssh-chain-fock-dimer` Fock 二聚体谱与张量积构件。
- [x] Layer B14：`cm-ssh-chain-fock-dimer-block` 两粒子二聚体零模与局域 Fock 块。
- [x] Layer B15：`cm-ssh-chain-global-zero` 全局张量积零模。
- [x] Layer B16：`cm-ssh-chain-local-block` 局域 Fock 块谱与能量可加性。
- [x] Layer B17：`cm-ssh-chain-decomposition` 局部二聚体算子分解（21 章 / 80 个定理编号 / 104 个 Lean 声明）。

框架完成后，下一章继续复用本规范。
