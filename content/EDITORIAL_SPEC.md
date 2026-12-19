# ToolNest 内容规范（Editorial Spec）

> 这份文档是写手与自动化流水线共同的合同。
> 目标是让每一篇文章都满足同一个标准：**一个忙碌的专业人士读完，能直接动手做一件事**，
> 而不是「读了一篇关于这个话题的博客」。

---

## 1. 为什么写这份规范

AdSense 判定「低价值内容」看三件事：

1. **独特价值** —— 这段内容是不是别处没有的？有没有需要读者动脑的推导、算例、边界情况？
2. **可信度** —— 作者是谁？方法论公开吗？引用的是原始资料还是二手转述？
3. **内容深度** —— 是薄薄一层，还是能撑起一个「专门做这件事的网站」？

三件事都是靠**每篇都做到位**累积出来的，不是靠堆数量。所以：**宁可少写一篇，也要把这
一篇写扎实。** 不要为了凑页数写没有信息量的文章。

---

## 2. 文件格式

每篇文章 = `content/posts/` 下一个 `.md` 文件，文件名 = slug。

```
---
title: Net 15 vs Net 30: Which Payment Term to Offer in 2026
slug: net-15-vs-net-30
kind: guide
category: invoicing
summary: Net 15 and Net 30 differ by 15 days of cash flow and a measurable amount of late-payment risk. Here is the arithmetic, the statutory context, and how to pick.
published: 2026-12-20
updated: 2026-12-20
---

正文（Markdown）。

:::faq
Q: 问题？
A: 答案。
:::

:::sources
- [显示名](https://已核验的URL)
:::
```

### front matter 字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `title` | ✅ | ≤ 60 字符。写给搜索者看，不要堆关键词。 |
| `slug` | ✅ | 小写短横线，与文件名一致。改 URL 等于改链接，尽量一次定稿。 |
| `kind` | ✅ | `guide` / `compare` / `tool`（见下） |
| `category` | ✅ | `invoicing` `freelance` `finance` `career` `devops` `productivity` `quickmath` 之一 |
| `summary` | ✅ | 120–155 字符。**同时**用作 meta description 和卡片摘要。必须包含具体数字或具体判断，不能是套话。 |
| `published` | ✅ | `YYYY-MM-DD` |
| `updated` | ✅ | `YYYY-MM-DD`，与 published 相同即可（未来复审时再改） |

### 三种 kind

| kind | URL | 用途 |
|---|---|---|
| `guide` | `/guides/<slug>/` | 主题指南：解释一类问题的完整做法 |
| `compare` | `/compare/<slug>/` | 对比决策：A 和 B 到底差在哪、怎么选 |
| `tool` | `/tools/<slug>/how-it-works/` | **某个工具的原理页**。slug 必须与工具页 slug 一致（见 `content/tools.py` / `tools_extra.py`） |

---

## 3. Markdown 子集

用 `tools/markdown.py` 支持的语法，**不要写 HTML**（会被转义成文字）。

支持：标题、段落、有序/无序列表（两级）、GFM 管道表格、围栏代码块、引用块、
水平线、`![alt](/img/x.png)` 图片、`**粗体**`、`*斜体*`、`~~删除线~~``、`[文字](链接)`。

**不要用**：HTML 标签、脚注、任务列表、嵌套超过两级的列表、标题超过 `###`、
没有对应文件的图片路径。

---

## 4. 结构要求

### 通用骨架（按顺序）

1. **开篇 2–4 句直接给结论。** 不要「在当今快节奏的商业环境中……」这种开场。
   第一段就要让读者知道这篇解决什么问题、他会得到什么数字。
2. **正文 900–1800 词。** 少于 900 词说明挖得不深；多于 1800 词通常在灌水。
3. **至少 1 个表格**（Markdown 管道表格），承载可比较的数据：费率、条款、阈值、
   算例对照。没有可比数据的文章请重新选题。
4. **至少 1 个完整算例**，给出输入、逐步推导、结果、结论。算例里的数字要自洽，
   自己算一遍。
5. **至少 2 个内链**指向站内工具（用真实 slug，格式 `/tools/<slug>/`），
   至少 1 个内链指向站内其他文章（`/guides/<slug>/` 或 `/compare/<slug>/`）。
6. **FAQ 块 3–5 条。** 写真正会被问到的、会让人犹豫的问题，答案要具体（含数字或条件），
   不要「这取决于你的情况」这种废话。
7. **sources 块 2–5 条**，只从 `content/citations.py` 的 `SOURCES` 里取，
   正文里必须真的引用（写清推出了什么结论）。

### kind = guide 额外要求

- 结构建议：结论 → 背景/为什么重要 → 关键概念 → 分步做法（含表格或算例）→
  常见错误 → 延伸阅读。
- 至少一个「常见错误」小节（`### Common mistakes` 或 `## 常见错误`），
  列 3–5 条真实的坑。

### kind = compare 额外要求

- 结构建议：结论（谁更适合谁，一句话说清）→ 对比表（至少 5 行维度）→ 逐项展开 →
  决策树（什么情况选 A、什么情况选 B）→ 什么时候两个都不该选。
- 必须有一个 **decision table**（Markdown 表格），行是「情况」，列是「选 A / 选 B」。

### kind = tool（原理页）额外要求

这是**最能体现专业性**的一类文章，必须做到：

1. **公式写清楚**：用代码块写出计算式（不是用自然语言含糊描述）。
2. **每个输入字段单独解释**：叫什么、什么单位、典型值、填错会怎样。
3. **至少 2 个算例**，其中一个刻意踩边界（0、负数、超大值、四舍五入临界点），
   并说明结果为什么是这样。
4. **四舍五入与精度说明**：保留几位小数、在哪一步舍入、为什么这么处理。
5. **不做什么**：明确写出这个工具**不**覆盖哪些情况（例：不含增值税的逆算、
   不处理多币种、忽略汇率变动）。
6. **引用权威来源**：SLA 页引 Google SRE，JSON 页引 RFC 8259，税务页引 IRS，
   HTTP/接口页引 RFC。

---

## 5. 语言与风格

- **英文**（站点语言 en-US）。标点用半角，数字用阿拉伯数字。
- 人称用 "you" 和 "we"。不要 "one might argue"，直接说。
- 句子尽量短。一句话超过 35 词就拆开。
- **禁止套话**：no "in today's fast-paced world"、no "it's important to note that"、
  no "delve into"、no "unlock"、no "game-changer"、no "leverage"（当动词滥用时）、
  no "seamless"、no "robust solution"、no "navigate the complexities"。
- **禁止空洞的最高级**：不要 "the most comprehensive guide"、"the best tool"。
- 数字要具体：说 "Net 30 means 30 days from the invoice date"，不要 "a reasonable
  payment window"。
- 不吹自己的工具。每篇最多提一次「本站有对应的工具」，其余让内容自己说话。

### 事实与不确定性

- **税率、法定利率、阈值会变。** 除非引用了具体来源，否则一律写成「示例数值，
  请按你所在司法辖区核对」。禁止写「美国联邦自雇税是 15.3%」这种无出处断言。
- 涉及税务、法律、劳动法时，必须有一句免责说明，指向专业顾问或官方来源。
- 不虚构统计数字。不写「研究显示 73% 的自由职业者……」这种来源不明的数据。

---

## 6. 引用规则

`sources` 块的 URL **只能**来自 `content/citations.py` 里已核验的链接。

理由：指向 404 的「权威引用」比没有引用更糟 —— 它说明作者没真的打开过原始资料。
构建时 `tools/check_sources.py` 会逐条校验；站外链接还会在构建后做一次
HTTP 可达性抽查。

格式：

```
:::sources
- [IRS — Standard mileage rates](https://www.irs.gov/tax-professionals/standard-mileage-rates)
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
:::
```

---

## 7. 写完之后自检

提交前逐条对照：

- [ ] 正文 900–1800 词（`python content/loader.py` 会打印词数）
- [ ] 开头 2–4 句就有结论
- [ ] 至少 1 个表格 + 至少 1 个完整算例
- [ ] 至少 2 个工具内链（slug 真实存在）+ 1 个文章内链
- [ ] FAQ 3–5 条，答案具体
- [ ] sources 2–5 条，全部来自 `content/citations.py`
- [ ] 算例里的数字自己重算过，自洽
- [ ] 没有任何 HTML 标签
- [ ] 没有套话、没有空洞最高级
- [ ] 税务/法律内容带免责说明

---

## 8. 站点地图（当前批次）

见 `content/PLAN.md`。写手只领自己那几篇，写到 `content/posts/<slug>.md`，
不要改别人的文件，也不要改 `build.py`。
