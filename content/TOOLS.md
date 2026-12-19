# 工具清单（写手内链参考）

站点 16 个工具的 slug、类别和一句话说明。写文章时用**根相对路径**内链：
`/tools/<slug>/`（不要写绝对域名，否则会被当成外链）。

| slug | 类别 | 工具 | 一句话 |
|---|---|---|---|
| `invoice-generator` | invoicing | Invoice Generator | 生成带行项目、折扣、税率与到期日的发票，可打印为 PDF |
| `freelance-rate-calculator` | freelance | Freelance Rate Calculator | 由目标年收入、业务成本、税率与利润率倒推小时费率 |
| `profit-margin-calculator` | finance | Profit Margin Calculator | 区分 markup 与 margin，并反推达成目标毛利率所需售价 |
| `break-even-calculator` | finance | Break-Even Calculator | 由固定成本、变动成本与售价算保本点（单位数或工时） |
| `job-offer-comparison` | career | Job Offer Comparison | 把两份 offer 折算成同一口径的年化价值（薪资、奖金、股权、通勤、税） |
| `sla-uptime-calculator` | devops | SLA Uptime Calculator | 由可用性目标算误差预算、允许停机时长与预算消耗率 |
| `meeting-cost-calculator` | productivity | Meeting Cost Calculator | 由人数、时薪、时长与频率算会议成本，并给出 15 分钟精简的节省额 |
| `percentage-calculator` | quickmath | Percentage Calculator | 百分比增加/减少、占比、百分点变化与「A 是 B 的百分之几」 |
| `timezone-meeting-planner` | quickmath | Time Zone Meeting Planner | 多时区重叠窗口计算，标注全员可开会与部分可开的时段 |
| `unit-converter` | quickmath | Unit Converter | 长度/质量/体积/面积/速度/时间/数据量/温度等单位族换算 |
| `payroll-calculator` | career | Payroll Calculator | 由时薪、工时与扣项估算税前到手（按简化联邦/州参数） |
| `vat-calculator` | finance | VAT Calculator | 含税/不含税互算，含多国预设税率与 reverse charge 模式 |
| `overtime-pay-calculator` | career | Overtime Pay Calculator | 正常工时、加班倍率、双倍时段的工资合计 |
| `loan-payment-calculator` | finance | Loan Payment Calculator | 等额本息月供、摊还表、首年利息构成与提前还款省息 |
| `json-formatter` | devops | JSON Formatter | 校验、格式化、压缩 JSON，报告错误位置与键统计 |
| `word-counter` | productivity | Word Counter | 词数、字符数、行数、阅读时长、关键词频次与密度 |

## 每篇工具原理页必须对应的工具

写 `kind=tool` 文章时：

1. 在 `content/tools.py` 或 `content/tools_extra.py` 里找到该 slug 的条目，读
   `explain`（现有口径说明）、`how_to`（操作步骤）、`faq`（现有问答）。
2. 在 `static/app.js` 里搜该工具的 js key（见下表），读它的 `calc` 函数——
   **公式、四舍五入位置、边界处理必须以 app.js 的实际代码为准**，
   不要凭 `explain` 的散文推测。

| slug | app.js 里的 js key | 计算函数大致位置 |
|---|---|---|
| `invoice-generator` | `invoice` | app.js:56 |
| `freelance-rate-calculator` | `rate` | app.js:143 |
| `profit-margin-calculator` | `margin` | app.js:181 |
| `break-even-calculator` | `breakeven` | app.js:234 |
| `job-offer-comparison` | `offer` | app.js:284 |
| `sla-uptime-calculator` | `sla` | app.js:332 |
| `meeting-cost-calculator` | `meeting` | app.js:374 |
| `percentage-calculator` | `percent` | app.js:408 |
| `timezone-meeting-planner` | `tz` | app.js:482 |
| `unit-converter` | `unit` | app.js:638 |
| `payroll-calculator` | `payroll` | app.js:764 |
| `vat-calculator` | `vat` | app.js:808 |
| `overtime-pay-calculator` | `overtime` | app.js:864 |
| `loan-payment-calculator` | `loan` | app.js:906 |
| `json-formatter` | `json` | app.js:994 |
| `word-counter` | `words` | app.js:1122 |

（行号会随 app.js 改动漂移，以搜索结果为准。）
