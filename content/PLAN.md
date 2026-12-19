# 内容生产计划（2026-12-18 批次）

目标：把站点从「工具壳子」变成「有独特专业价值的内容站」。
判定标准：AdSense 审稿人打开任意一篇长文，能看到 **别人没有的东西**（推导、算例、
边界情况、方法论），并且能顺着引用找到原始资料。

## 总量

| 类型 | 现有 | 本批新增 | 合计 |
|---|---|---|---|
| kind=guide | 3 | 12 | 15 |
| kind=compare | 2 | 6 | 8 |
| kind=tool（原理页） | 0 | 16 | 16 |
| 工具页（非文章） | 16 | 0 | 16 |
| **长文合计** | **5** | **34** | **39** |

另有：法律与信任页扩充、作者/审核流程页、来源索引页、方法论页、图表与截图若干。

## 本批 slug 清单

### kind = tool（16 篇，URL = `/tools/<slug>/how-it-works/`）

| slug | title | category |
|---|---|---|
| invoice-generator | How the Invoice Generator Calculates Tax, Discounts and Totals | invoicing |
| freelance-rate-calculator | How the Freelance Rate Calculator Turns an Income Goal Into an Hourly Rate | freelance |
| profit-margin-calculator | How the Profit Margin Calculator Separates Markup From Margin | finance |
| break-even-calculator | How the Break-Even Calculator Splits Fixed and Variable Costs | finance |
| job-offer-comparison | How the Job Offer Comparison Tool Values Equity, Bonus and Benefits | career |
| sla-uptime-calculator | How the SLA Uptime Calculator Turns an Availability Target Into an Error Budget | devops |
| meeting-cost-calculator | How the Meeting Cost Calculator Prices the Hour a Meeting Consumes | productivity |
| percentage-calculator | How the Percentage Calculator Handles Increase, Decrease and Margin | quickmath |
| timezone-meeting-planner | How the Timezone Planner Finds the Overlap Window That Actually Works | productivity |
| unit-converter | How the Unit Converter Rounds and Reports Each Unit Family | quickmath |
| payroll-calculator | How the Payroll Calculator Separates Gross Pay From Take-Home Pay | career |
| vat-calculator | How the VAT Calculator Splits Net and Gross Amounts | finance |
| overtime-pay-calculator | How the Overtime Pay Calculator Applies the Premium | career |
| loan-payment-calculator | How the Loan Payment Calculator Builds an Amortization Schedule | finance |
| json-formatter | How the JSON Formatter Parses, Validates and Re-serializes Your Data | devops |
| word-counter | How the Word Counter Counts Words, Characters and Read Time | productivity |

### kind = guide（12 篇，URL = `/guides/<slug>/`）

| slug | title | category |
|---|---|---|
| invoice-payment-terms-guide | Net 15 vs Net 30 vs Net 45: How to Choose a Payment Term Your Clients Will Actually Pay | invoicing |
| invoice-late-payment-guide | Chasing Late Invoices: An Escalation Ladder That Gets Paid | invoicing |
| vat-invoice-guide | What a VAT Invoice Has to Show, and How to Number It | invoicing |
| freelance-pricing-models-guide | Hourly, Fixed or Value-Based: Choosing a Pricing Model That Scales | freelance |
| freelance-scope-guide | Scope Creep: How to Write Change Request Terms That Work | freelance |
| self-employment-tax-guide | Self-Employment Tax and Quarterly Estimates, Step by Step | finance |
| markup-vs-margin-guide | Markup vs Margin: The Percentage Confusion That Costs Money | finance |
| payroll-cost-guide | The Real Cost of a Hire: Employer Taxes and Benefits on Top of Salary | career |
| overtime-compliance-guide | Overtime Rules: Regular Time, Premium Pay and Exempt Status | career |
| on-call-rotation-guide | On-Call Rotations That People Survive: Fairness, Load and Handoff | devops |
| api-pagination-guide | Offset vs Cursor Pagination: Choosing One for Data That Keeps Changing | devops |
| meeting-fatigue-guide | Meeting Fatigue: Measuring the Cost and Cutting the Meetings That Earn It | productivity |

### kind = compare（6 篇，URL = `/compare/<slug>/`）

| slug | title | category |
|---|---|---|
| net-30-vs-net-60 | Net 30 vs Net 60: Trading Cash Flow for Client Confidence | invoicing |
| employee-vs-contractor | Employee vs Contractor: Comparing the Two Ways to Pay for the Same Work | career |
| raise-vs-bonus | Raise vs Bonus: Which One Actually Changes Retention | career |
| sla-availability-tiers | SLA Availability Tiers: 99.9 vs 99.95 vs 99.99 | devops |
| hourly-vs-value-based-pricing | Hourly vs Value-Based Pricing: When the Meter Stops Being the Point | freelance |
| fixed-fee-vs-retainer | Fixed Fee vs Retainer: How to Predict Your Income | freelance |

## 写作批次划分（并行）

| 批次 | 负责范围 | 篇数 |
|---|---|---|
| A1 | tool: invoice-generator, vat-calculator | 2 |
| A2 | tool: freelance-rate-calculator, profit-margin-calculator | 2 |
| A3 | tool: break-even-calculator, loan-payment-calculator | 2 |
| A4 | tool: job-offer-comparison, payroll-calculator, overtime-pay-calculator | 3 |
| A5 | tool: sla-uptime-calculator, json-formatter | 2 |
| A6 | tool: meeting-cost-calculator, percentage-calculator | 2 |
| A7 | tool: timezone-meeting-planner, unit-converter, word-counter | 3 |
| B1 | guide: invoice-payment-terms-guide, invoice-late-payment-guide, vat-invoice-guide | 3 |
| B2 | guide: freelance-pricing-models-guide, freelance-scope-guide | 2 |
| B3 | guide: self-employment-tax-guide, markup-vs-margin-guide | 2 |
| B4 | guide: payroll-cost-guide, overtime-compliance-guide | 2 |
| B5 | guide: on-call-rotation-guide, api-pagination-guide | 2 |
| B6 | guide: meeting-fatigue-guide | 1 |
| C1 | compare: net-30-vs-net-60, employee-vs-contractor | 2 |
| C2 | compare: raise-vs-bonus, sla-availability-tiers | 2 |
| C3 | compare: hourly-vs-value-based-pricing, fixed-fee-vs-retainer | 2 |

每篇写手必须先读 `content/EDITORIAL_SPEC.md` 与 `content/citations.py`，
只写自己那几篇，写到 `content/posts/<slug>.md`。
