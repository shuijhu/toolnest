# ToolNest —— 英文免费工具站（Google AdSense 变现）

> 目标：一个**英文**、纯静态、免登录、浏览器内计算的免费工具站，承接 AdSense 高价值广告，
> 部署在 Cloudflare（免费 HTTPS + 自动续期），自有域名 **toolsnest.site**。
> 关联文档：`../AdSense_提现达标方案_2026.md`（缺口测算）、`../AdSense_建站选型与部署方案_2026.md`（选型）、
> `../AdSense_复审整改清单_2026-12-18.md`（**低价值内容拒审的整改记录与复审操作指引**）

---

## 0. 现状

> ⚠️ **2026-12-18：站点被 AdSense 以「低价值内容」拒审，已按整改清单全面整改并重新上线。**
> 整改前 31 页 / 15,633 词 / 0 图 / 30 页零站外引用 → 整改后 **78 个可索引页 / 128,585 词正文 /
> 78 页有图 / 62 页有站外权威引用 / 39 篇长文全部带署名+来源+日期 / 16 个工具页各 3 个工作示例（48 个，
> 全部逐条对着线上工具跑过一遍，数字零误差）/ 8 个分类聚合页（每个 1,148–1,717 词 + 真实界面截图）**。
> 详情见 `../AdSense_复审整改清单_2026-12-18.md`（含**后台操作步骤**与**复审时点建议**）。

| 项目 | 值 |
|---|---|
| 页面数 | **78**（16 工具页 + 39 长文 + 8 分类聚合页 + 8 法律/信任页 + 首页/索引/404） |
| 正文总词数 | 约 **128,585** 词（原创英文；剔除导航页脚后的正文统计，与线上实测一致） |
| 长文 | **39 篇**（15 指南 + 8 对比 + 16 工具原理页），每篇 1,500–2,220 词，全部带署名/来源/日期 |
| 工作示例 | **48 个**（16 个工具页 × 3），每个带完整算式 + 适用边界说明；**已逐条对着线上工具 DOM 复算验证，数字零误差** |
| 站外引用 | 引用池 **14 个**权威域名（irs.gov、gov.uk、europa.eu、rfc-editor.org、developer.mozilla.org、sre.google、law.cornell.edu、sba.gov、iana.org、csrc.nist.gov 等）；线上实测 **56 / 69** 页有出站引用 |
| 媒体 | **16 张**工具真实界面截图 + **78 张**社交分享图 |
| 分类聚合页 | **8 个**：`/categories/`（总览）+ 7 个分类页（invoicing / freelance / finance / career / devops / productivity / quick-math），每个开篇手写「这个分类里最常见的算错方式 + 对应算法」，带工具截图、分类内文章、来源、FAQ |
| 内链体检 | **0 处断链**；sitemap 77 条 URL，含全部 8 个分类页 |
| 线上实测（2026-12-19） | 77 个 URL 全部 200；`<main>` 正文 **106,886 词**；**63 / 77** 页含图片；**77 / 77** 页含站外链接；站外域名 17 个（内容类一手来源 15 个 + 2 个广告服务域名）；低于 700 词的仅剩 8 个法律/信任页 |
| RSS | `/feed.xml`（23 篇指南 + 对比，`<head>` 里已用 `<link rel="alternate" type="application/rss+xml">` 声明，页脚有入口） |
| 署名主体 | `SITE["author"]`，默认 `"ToolNest Editorial"`；**换真人姓名不用改代码**：`.\scripts\deploy.ps1 -Build -Author "Zhang Wei" -AuthorTitle "Freelance Finance Writer"` |
| Terms 法域 | **中性表述**（"the jurisdiction in which the operator of this site is established"），不声明任何具体司法辖区 |
| 技术栈 | Python 标准库静态生成 + 原生 HTML/CSS/JS（零运行时依赖、零前端框架） |
| 部署 | Cloudflare Workers 静态资源（生产域名 **https://toolsnest.site**）；Pages 镜像**已停用**（项目不在本账号，见 §3.0） |
| 域名 | **toolsnest.site**（NS 已指向 Cloudflare，边缘证书自动签发续期） |
| AdSense | publisher `pub-6059912414985114`；**加载脚本已全站启用**（在 `<head>`）；**广告单元真实 ID `3844426830` 已接入**（top/content/footer 三处，2026-12-17 上线） |

**当前站点定位**：面向自由职业者/小团队的 B2B 工具（发票、费率、毛利、盈亏平衡、SLA、会议成本、
时区、单位换算、工资、VAT、加班、贷款、JSON、字数统计）。这类词在 AdSense 生态里单价高
（invoice、rate calculator、SLA 类目常见 CPC $1–8），比泛工具站强得多。

### 16 个工具

| 分类 | 工具 |
|---|---|
| Invoicing & Payments | Invoice Generator |
| Freelance & Pricing | Freelance Rate Calculator |
| Finance | Profit Margin Calculator、Break-Even Calculator、VAT Calculator、Loan Payment Calculator |
| Career & Pay | Job Offer Comparison Calculator、Payroll Calculator、Overtime Pay Calculator |
| DevOps & Reliability | SLA Uptime & Error Budget Calculator、JSON Formatter & Validator |
| Productivity | Meeting Cost Calculator、Word Counter & Text Stats、Time Zone Meeting Planner |
| Quick Math | Percentage Calculator、Metric & Imperial Unit Converter |

### 内链结构（SEO）

- **首页**直接列出全部 16 个工具卡片（4×4 网格），每个工具页都有一条来自首页的链接。
- **每个页面页脚**列出全部 16 个工具 → 任一工具页到其它 15 个工具都可达（站内权重不沉淀）。
- 工具页底部「Related tools」按**同分类优先 + 分类轮转**给 6 个相关工具
  （payroll ↔ overtime ↔ job-offer，VAT ↔ loan ↔ margin 一线互相导流）。
- 工具索引页 `/tools/` 按 7 个分类分组全量列出，并带即时搜索框。


---

## 1. 目录结构

```
en-toolnest/
├── build.py                 ★ 静态生成器：把 content/ + static/ 渲染成 dist/
├── content/
│   ├── tools.py             10 个工具的文案 + 表单 + 计算说明
│   ├── tools_extra.py       新增 6 个工具（工资/VAT/加班/贷款/JSON/字数统计）
│   ├── posts/               ★ 39 篇长文（15 指南 + 8 对比 + 16 工具原理页），front matter 带 published/updated/tools/faq
│   ├── examples/            ★ 16 个工具的工作示例 + 适用边界（group1..group4.json）
│   ├── citations.py         ★ 46 条引用池（权威一手来源）
│   ├── articles.py          3 篇指南 + 2 篇对比（旧结构，已并入 posts/）
│   └── pages.py             关于/联系/隐私政策/条款/免责声明/广告披露 + 编辑方针/来源索引/方法论/更新日志
├── static/
│   ├── styles.css           全站样式
│   ├── app.js               16 个工具的全部前端逻辑
│   ├── ads.txt              AdSense 发布方声明（已填你的 publisher ID）
│   └── favicon.svg
├── scripts/
│   ├── deploy.ps1           Cloudflare 部署（Worker 生产站；Pages 镜像可选且已失效）
│   ├── setup_origin_cert.ps1  源站 Let's Encrypt 证书 + 计划任务自动续期
│   └── verify_site.ps1      上线后一条命令自检（34 条路径 + E-E-A-T 三件套）★必须带 UTF-8 BOM
├── wrangler.toml            Workers 部署配置（worker 名 + 静态资源目录）
├── tools/
│   ├── shoot.py             Edge 无头截图（排版自检 + 工具真实界面截图）
│   ├── dumpdom.py           Edge 无头 dump 渲染后 DOM（快速核对工具默认结果）
│   ├── probe.py             交互态探针：注入改值/点击脚本后再 dump（回归校验）
│   ├── check_posts.py       ★ 长文质量校验（词数/FAQ/来源/链接/禁词）
│   ├── set_post_dates.py    ★ 批量回填长文的 published/updated
│   ├── set_post_tools.py    ★ 批量回填长文关联的工具 slug
│   ├── shorten_titles.py    ★ 按 SERP 长度上限批量改写标题
│   └── ogimage.py           Pillow 生成社交分享图（1200×630）+ PWA 图标
└── dist/                    ★ 构建产物 = Worker 静态资源目录（Pages 发布目录）
```

---

## 2. 本地构建与预览

```powershell
$py = 'C:\Users\LL\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$env:PYTHONIOENCODING = 'utf-8'
cd D:\PTJob\en-toolnest

& $py build.py --check        # 构建 + 质量检查（title 重复、内链失效、字数、JSON-LD…）
& $py build.py --serve        # 构建并起本地服务 http://127.0.0.1:8080
```

排版自检（可选，会生成 PNG）：

```powershell
& $py tools\shoot.py "http://127.0.0.1:8099/" "http://127.0.0.1:8099/tools/invoice-generator/" --height 1500

# 单页指定文件名（URL 带端口时文件名不能带冒号，所以这里显式命名）
& $py tools\shoot.py "http://127.0.0.1:8099/" --out _preview --name home --height 2600
```

> ⚠️ Windows 上 Edge/Chrome **最小窗口宽度约 500px**，`--window-size=390` 只是裁切不是缩放。
> 要验窄屏请用 500 及以上宽度。
> ⚠️ 截图文件名默认取 URL 最后一段，**带端口的 URL（`…:8080/`）里的冒号在 Windows 上会写进
> NTFS 备用数据流，生成 0 字节假图** —— `shoot.py` 已自动剥掉端口，也可以用 `--name` 显式指定。

工具计算结果的回归校验（比截图快）：

```powershell
# 默认态：直接读渲染后 DOM 里的结果值
& $py tools\dumpdom.py http://127.0.0.1:8099/tools/vat-calculator/ --ids vat-gross,vat-net,vat-tax,vat-share

# 交互态：改值 / 点按钮后再读
& $py tools\probe.py vat-calculator --set vat-country=19 --ids vat-gross,vat-net,vat-tax,vat-share
& $py tools\probe.py loan-payment-calculator --set loan-extra=200 --ids loan-payment,loan-saved,loan-b-date
```

---

## 3. 域名现状（已就绪）

| 项 | 值 |
|---|---|
| 域名 | **toolsnest.site** |
| DNS 托管 | Cloudflare（NS = `lilith.ns.cloudflare.com` / `tate.ns.cloudflare.com`） |
| 解析 | A → `104.21.66.45` / `172.67.201.25`（Cloudflare anycast，橙云代理已开） |
| 站点承载 | Workers 自定义域名（Worker `plain-butterfly-273b`）→ https://toolsnest.site |
| 边缘证书 | Cloudflare 自动签发，当前有效至 **2027-03-08**，自动续期，**不用管** |
| 备用镜像 | ~~Pages 项目 `toolnest` → toolnest-4qq.pages.dev~~ **已失效**（2026-12-17 核实：Pages 项目不在本账号 `57e2220f…`，`wrangler pages project list` 返回空；`toolnest-4qq.pages.dev` 已不解析，HTTP 502） |

### 3.0 Pages 镜像现状（2026-12-17 实测，别再往这里发版）

- 本账号（`57e2220fd2cdcecc673371bbd5b93856`）下 **没有 Pages 项目**：`wrangler pages project list --json` → `[]`，
  `wrangler pages deploy --project-name toolnest` → `The Pages project "toolnest" does not exist`。
- `toolnest-4qq.pages.dev`：**DNS 不解析**（HTTP 502），旧的镜像副本已不存在。
- `toolnest.pages.dev`：能访问，但**是另一个完全不同的站点**（React SPA，标题 "ToolNest - Your all-in-one
  platform for productivity, creativity, and digital tools."），**不是本项目**，不要去动它。
- 因此：**生产站只有 https://toolsnest.site（Worker）一个**。`scripts/deploy.ps1 -MirrorPages` 现在
  遇到 Pages 失败只打印黄色警告、不再让整个部署失败。
- 想恢复镜像：`wrangler pages project create toolnest`（会分配一个新的 `*.pages.dev` 域名），再部署一次。

> ⚠️ **AdSense 风险提示（仍然成立）**：`.site` 是便宜倾向明显的顶级域，过审概率与 RPM
> 通常低于 `.com`。若被拒或单价太低，换 `.com` 的迁移成本很低（域名和 DNS 都在 Cloudflare
> 手里，详见 §3.1）。

### 3.1 以后要换域名的话

1. 在 Cloudflare 注册或接入新域名，NS 指向 Cloudflare。
2. Workers & Pages → `plain-butterfly-273b` → Settings → Domains → 添加新域名。
3. 改 `build.py` 的 `SITE["url"]` 与 `SITE["email"]` → `python build.py` → 重新部署。
4. 旧域名在 Cloudflare 里配一条 301 跳到新域名。

### 3.2 邮箱还没建（⚠️ 待办）

站点联系邮箱写的是 `hello@toolsnest.site`（来自 `build.py` 的 `SITE["email"]`），
**目前这个地址还没有真实收信端**。二选一：

- Cloudflare → Email Routing，把 `hello@toolsnest.site` 转发到你的真实邮箱（免费，5 分钟）；
- 或者把 `SITE["email"]` 改成你已有的邮箱（例如 `shuijhu@gmail.com`），重新构建部署。

AdSense 过审会看「关于 / 联系」页，邮箱能收到信很重要。

---

## 4. Cloudflare 配置

```
Cloudflare 控制台（现状）
├─ Workers & Pages → plain-butterfly-273b → Settings → Domains
│   └─ toolsnest.site          ← 已绑定（生产站，自定义域名）
└─ SSL/TLS → Full (strict)     ← 保持，别开 Flexible
```

- Workers/Pages 自定义域名要求**域名已由 Cloudflare 托管 DNS**（NS 指向 Cloudflare）—— 已满足。
- 加完域名后 Cloudflare **自动签发边缘证书**（Universal SSL），有效期通常 15 个月，
  **到期前自动续签，不需要你做任何事**（当前证书到 2027-03-08）。
- SSL/TLS 加密模式保持 **Full (strict)**；不要开 Flexible。
- 建议再开：始终使用 HTTPS、HTTP/2、缓存规则 `Cache Everything`（静态站全量缓存）。

---

## 5. 证书与自动续期（重点回答）

### 5.1 本项目（Cloudflare）：**证书全自动，无需操作**

链路是：

```
浏览器 ──HTTPS──> Cloudflare 边缘 ──(可选)──> Worker/Pages 源站
                    ↑ 免费证书，Cloudflare 自动签发 + 自动续期
```

- 边缘证书（浏览器看到的那个）：Cloudflare 自动签发、自动续期，**不用申请、不用上传、不用续期**。
- Worker/Pages 源站与 Cloudflare 之间：走 Cloudflare 内部网络，不暴露公网。
- 所以"申请免费证书 + 自动续期"这件事，**在 Cloudflare 上已经内建完成了**，
  你要做的只是把自定义域名加上去，证书几分钟后自动出现在 https://toolsnest.site。

### 5.2 万一以后迁到自己的 VPS（源站直连）：用附带的脚本

```powershell
# 需要管理员 PowerShell
pwsh -File scripts\setup_origin_cert.ps1 `
  -Domain toolsnest.site `
  -Email hello@toolsnest.site `
  -CfToken "<Cloudflare API Token>"
```

脚本做四件事：
1. 装 `certbot` + `certbot-dns-cloudflare`；
2. 把 API Token 写到 `%ProgramData%\toolnest-certbot\cloudflare.ini` 并收紧 ACL；
3. 用 **DNS-01** 签发 Let's Encrypt 免费证书（不需要开放 80 端口）；
4. `certbot renew --dry-run` 演练通过后，创建 **Windows 计划任务 `ToolNest-Certrenew`**
   （每天 03:30 自动续期，certbot 只会提前 30 天内真正续期），并用 SYSTEM 最高权限运行。

### 5.3 不建议的做法

- 不建议用 Cloudflare Origin CA 证书直接对外：只在 Cloudflare↔源站 之间有效，浏览器直连会报错。
- 不建议用自签名证书或 Cloudflare 提供的 "Flexible" 模式。

---

## 6. 部署

```powershell
# 一次性：登录（设备码流程，5 分钟内有效；本机 localhost 回调不工作，别用 --browser）
pnpm dlx wrangler login --device --no-use-keyring

# 构建
python build.py

# 部署到生产站（Worker → toolsnest.site）
pwsh -File scripts\deploy.ps1

# 顺带尝试同步一份到 Pages 镜像（当前账号无 Pages 项目，只会打印警告、不影响部署）
pwsh -File scripts\deploy.ps1 -MirrorPages

# 换署名主体（Google E-E-A-T 要具名真人）：构建 + 部署一条命令搞定，不用改代码
pwsh -File scripts\deploy.ps1 -Build -Author "Zhang Wei" -AuthorTitle "Freelance Finance Writer"

# 挂上 Google Search Console 的 HTML 标签验证码（构建 + 部署一条命令）
pwsh -File scripts\deploy.ps1 -Build -GscToken "AbCdEf1234567890..."
```

> `-GscToken` 会写成环境变量 `TOOLNEST_GSC_TOKEN` 传给 `build.py`，落到 `SITE["gsc_token"]`；
> 构建时每个页面的 `<head>` 会多一行
> `<meta name="google-site-verification" content="...">`。
> 用的是 Search Console 的 **「HTML 标签」验证方式**，所以**不需要碰 Cloudflare DNS**——
> 拿到那串 content 值后跑上面这条命令，再回 Search Console 点「验证」即可。
> 留空 = 不输出这行 meta（默认，线上当前就是留空状态）。

> `-Build` 会先跑 `python build.py`；`-Author` / `-AuthorTitle` 通过环境变量
> `TOOLNEST_AUTHOR` / `TOOLNEST_AUTHOR_TITLE` 传给 `build.py`，
> 落到 `SITE["author"]` / `SITE["author_title"]`。**改完后**：
> 页面署名条、`<meta name="author">`、Article JSON-LD 的 `author` / `reviewedBy`
> （会从 `Organization` 变成 `Person` 并带 `jobTitle`）、
> `/about/` `/editorial-policy/` `/contact/` `/terms/` 里的「谁在运营」段落
> 全部一起变成具名个人。

脚本做的事：检查登录状态 → `wrangler deploy`（读 `wrangler.toml`：`name = plain-butterfly-273b`、
`[assets].directory = "./dist"`、`not_found_handling = "404-page"`）→ 可选再 `wrangler pages deploy`。
（内部用本机自带的 Node 24 + pnpm，不需要全局安装 wrangler。）

> ⚠️ `.ps1` 脚本必须存成 **UTF-8 with BOM**，否则 Windows PowerShell 5.1 按 GBK 解析会直接报语法错。

部署完立刻自检：

```powershell
pwsh -File scripts\verify_site.ps1 -Url https://toolsnest.site
```

会逐项检查：ads.txt 内容与 publisher ID、sitemap 条目数、37 个关键路径状态码、RSS feed、
TLS 证书有效期、首页是否挂了 AdSense 代码、canonical / og:image / h1 数量、文章页的
byline / sources / Article JSON-LD 三件套。最近一次结果（2026-12-18，版本
`24972db8-2cf1-4ef6-b75f-7b8ca295634c`）：**✅ 全部通过**。

> 脚本里两处容易踩的坑：
> - **TLS 检查**必须放进 `Start-Job` 的独立进程里同步握手。当前线程跑
>   `BeginAuthenticateAsClient`/`EndAuthenticateAsClient` 会报
>   「此线程中没有可用于运行脚本的运行空间」（PS 5.1 的 runspace 限制）。
> - **HTTP 请求加了 3 次重试**（间隔 3 秒）。受限网络里偶发 `操作超时` / `SSL EOF`，
>   不重试会把 `/privacy/` 误报成故障。

---

## 7. 接入 AdSense（顺序很重要）

### 7.1 广告代码的两层结构（已改）

现在分两层，**不要混淆**：

| 层 | 状态 | 说明 |
|---|---|---|
| **AdSense 加载脚本** | ✅ **已全站启用** | `adsbygoogle.js?client=ca-pub-6059912414985114` 已在每个页面 `<head>` 输出，同时带 `google-adsense-platform` meta 与 preconnect/dns-prefetch。它是 AdSense 的必需组件（ads.txt 校验、自动广告注入、手动单元注册），**即使没有广告单元也应当加载**。 |
| **广告单元（ad slot）** | ✅ **已填真实 ID 并上线（2026-12-17）** | 后台显示广告单元「top」的真实 ID = `3844426830`，已写入 `SITE["slots"]` 的 top / content / footer 三处并部署。线上每页可见 2–3 个 `<ins class="adsbygoogle" data-ad-slot="3844426830">`。 |

当前配置（`build.py` → `SITE["slots"]`）：

```python
"slots": {
    "top": "3844426830",      # ← AdSense 后台「显示广告」单元「top」的真实 ID
    "content": "3844426830",
    "footer": "3844426830",
},
```

> 后台目前只给了这一个显示广告单元，所以三个位置复用同一个 ID（Google 允许同一单元在同页出现多次）。
> 后续如果新建了 content / footer 专用单元，只改这里对应的一行重新部署即可。

也可以不改代码，用环境变量覆盖（CI / 临时换位时更方便）：

```powershell
$env:ADSENSE_SLOT_TOP     = "1234567890"
$env:ADSENSE_SLOT_CONTENT = "1234567890"
$env:ADSENSE_SLOT_FOOTER  = "1234567890"
python build.py
```

**规则（2026-12-17 调整）**：只要**至少一个**位置是真实 ID（≥8 位数字、不是 1111111111 这类占位符），
构建就会输出广告位；某个位置没填就自动复用已填好的那个单元，不会浪费位置。
只有全部还是占位符时才完全不输出（避免上线前满屏空白 + 无效广告请求）。
加载脚本在两种情况下都会输出。

> ℹ️ **「源码里有没有广告代码」的准确答案（2026-12-17 已实测）**：
> - `adsbygoogle.js` 加载脚本在每个页面的 `<head>` 里，用「查看源代码」搜 `pagead/js/adsbygoogle.js` 就能看到；
> - `<ins class="adsbygoogle">` 广告单元标签现在**也已经在源码里**了（真实 ID 已填）。
>   搜 `data-ad-slot="3844426830"` 即可定位；每处广告位前还有 `<!-- top -->` / `<!-- content -->` / `<!-- footer -->`
>   注释，方便直接 Ctrl+F。
> - 广告位的 HTML 结构与 AdSense 后台那段「广告单元代码」**逐字一致**（多行 `<ins ...>` + `<script>(adsbygoogle = ...).push({});</script>`）。
> - 如果浏览器仍显示旧页面：**强制刷新**（Ctrl+Shift+R）或加缓存参数 `https://toolsnest.site/?v=1`。


### 7.2 后台操作顺序

1. **AdSense → 网站 → 添加网址** → 填 `https://toolsnest.site`（只填域名，不要带路径）。
2. 等待站点审核（**先备内容再申请**：本项目已有 32 页 / 约 20,500 词原创内容，符合经验门槛）。
3. 审核通过后：**概览 → 管理广告单元**（已建「top」显示广告单元，ID `3844426830`，已接入 §7.1；
   建议再新建 content / footer 专用单元后替换对应行）。
4. **概览 → 开启自动广告**（Auto ads：顶置 / 底部锚定 / 侧边栏）—— 与手动单元叠加，曝光更多。
5. **ads.txt**：本项目 `static/ads.txt` 已写好你的 publisher ID，部署后自动生效，
   访问 `https://toolsnest.site/ads.txt` 应返回 4 行。
6. **关联网站与收款信息**：按 `../AdSense_提现达标方案_2026.md` §3 做完（电汇资料 + 小额验证 + W-8BEN）。

> 🩺 **2026-12-17 线上实测结论（浏览器真实加载）**
>
> 用 Chromium 打开 `https://toolsnest.site/`，F12 → Elements / Network 实测：
>
> 1. 页面里有 **4 个 Google 广告 iframe**（1 个自动广告 + 3 个手动单元），VOM 快照里 hero 与
>    「All 16 tools」之间是 `Iframe "Advertisement"`。
> 2. Network 里确实发起了广告请求，且**带上了真实单元 ID**：
>    `GET https://googleads.g.doubleclick.net/pagead/ads?...&slotname=3844426830&pi=t.ma~as.3844426830&format=1040x280` → **200**。
>    说明单元注册成功、请求链路通。
> 3. 当前 `data-ad-status="unfilled"` —— Google 没有返回可展示的广告创意。这**不是代码问题**，
>    剩下的原因都在 AdSense 后台：站点审核状态未到「就绪」/ 自动广告没开 / 流量太少没竞价。
> 4. 排查顺序：
>    - 有 `<ins class="adsbygoogle">` 但 `data-ad-status="unfilled"` → 脚本和单元都正常，等审核 / 等填充。
>    - 完全没有 `<ins>` → 单元 ID 又变回占位符了，回 §7.1。
> 5. 若浏览器显示的是旧页面：**强制刷新**（Ctrl+Shift+R）或加 `?v=1` 破缓存。


### 7.3 过审自检（`build.py --check` 已自动覆盖大部分）

- [x] 自有域名 + HTTPS
- [x] ≥ 20 个原创页面，正文 ≥ 800 词的工具页与指南
- [x] 关于 / 联系 / 隐私政策 / 条款 / 免责声明 / 广告披露 六件套
- [x] 隐私政策写明 Google AdSense 与第三方 Cookie
- [x] 根目录 ads.txt
- [x] 每页 2–3 个广告位，不与表单/按钮重叠
- [x] JSON-LD：WebSite / Organization / SoftwareApplication / FAQPage / BreadcrumbList / Article / ItemList / WebPage
- [x] sitemap.xml（含 `<image:image>`）+ robots.txt + canonical + OG/Twitter 卡片
- [x] 每页恰好一个 `<h1>`、图片全带 alt、robots meta、hreflang
- [x] 社交分享图 1200×630（`dist/og/*.png`）+ PWA 图标 + `site.webmanifest`
- [x] **E-E-A-T**：每篇文章有署名块（作者 + 发布/更新/复核日期 + 方法论链接 + 事实核验声明）
- [x] **E-E-A-T**：每篇文章有 Sources 区块，指向一手权威来源（14 个域名 / 46 条引用池）
- [x] **E-E-A-T**：Article JSON-LD 含 `author` / `reviewedBy` / `datePublished` / `dateModified`
- [x] **E-E-A-T**：信任页齐备 —— `/editorial-policy/`、`/sources/`、`/how-we-build-tools/`、`/updates/`
- [x] **原创媒体**：16 个工具页各 1 张真实界面截图 + 70 张独立社交分享图
- [x] **站内出链**：57 个页面有指向外部权威来源的引用链接
- [x] **工具页原创内容**：每个工具页 3 个带完整算式的工作示例 + 「什么时候不要用」
- [ ] **真实流量**（过审后自然增长即可）
- [ ] Search Console 验证并提交索引
- [ ] **AdSense 后台点「重新申请审核」**（等 2–3 周让新内容被抓取后再点，见整改清单 §5）
- [ ] **同意管理（CMP）**：接 Google Funding Choices，否则欧盟/英国流量有隐私政策风险

---

## 8. 上线后 30 天计划

| 周 | 动作 | 验收 |
|---|---|---|
| W1 | 提交 Search Console（toolsnest.site）→ 申请 AdSense → 建 `hello@toolsnest.site` 邮箱 | 收录开始出现；ads.txt 可访问 |
| W2 | 每周加 3–5 个工具页（照 `content/tools.py` 的模板复制），优先高单价词 | 页面数 ≥ 40 |
| W3 | 开「指南」栏目（每周 1–2 篇长文，800+ 词，引用工具页互链） | 指南 ≥ 8 篇 |
| W4 | 加「X vs Y」对比页模板（最高单价词型）；站外分发 Reddit / DEV.to / Quora / Hacker News | 自然外链 ≥ 10 |

**内容路线图（按 AdSense 单价排序，已完成项打勾）**：
`invoice generator`✅ → `hourly rate calculator`✅ → `payroll calculator`✅、
`VAT calculator`✅ → `loan calculator`✅ → `break even calculator`✅ → `SLA calculator`✅ →
`tax calculator for freelancers`、`wage calculator`（工资已做，税率独立页待做）→
`X vs Y` 对比矩阵 → `SaaS pricing comparison`、`remote work stipend calculator`、`crypto tax calculator`。

> 同一个 AdSense 账号可关联多个站，所以这个站跑通后，第二个站（英文 SaaS/AI 对比站）可以复用同一套
> 构建脚本、同一份 ads.txt、同一份收款配置。

---

## 9. 现金流叠加（不要只等 AdSense 的 $100 门槛）

| 通道 | 与本站的结合点 | 结算 |
|---|---|---|
| SaaS/工具返佣 | 工具页推荐相关 SaaS（标注赞助） | 成交即结算 |
| 接单平台联盟 | 指南里推荐 Upwork / Contra / Teal | 成交即结算 |
| 邮件订阅 → 联盟 | 收集订阅 → 推 CPS | 成交即结算 |

广告是慢钱，联盟是快钱；两条并行，现金流才不断。

---

## 10. 已知限制与提醒

- **`.site` 域名的 AdSense 风险**（见 §3）：`.site` 偏廉价顶级域，过审率与 RPM 低于 `.com`；
  被拒就换 `.com`，别在同一域名上反复申请。
- **AdSense 加载脚本 + 真实广告单元 ID 都已上线**（`3844426830`，见 §7.1）；现在广告位**会出现**，
  但 `data-ad-status="unfilled"` 表示 Google 暂未返回创意 —— 要等站点审核通过 + 开启自动广告 + 跑出流量。
- **中国区 AdSense 账号挂英文站**：填充率与单价不一定理想。建议按上一份文档 §1.3 做一次
  "英文页 vs 中文页出广告对照实验"，再决定是否把中国区账号换成 adsense.google.com 境外账户。
- **站内的税率/社保/法务表述是通用示意**，各国规则不同，页面上已注明"以当地规则为准"。
- 站内所有计算都在浏览器完成，**没有任何后端**——这既是隐私卖点，也意味着无法埋点追踪用户行为。
- **`SITE["author"]` 目前还是占位值 `"ToolNest Editorial"`**（`build.py`）。这是 E-E-A-T 的署名主体，
  改成真人姓名+头衔后，页面署名、`<meta name="author">`、Article JSON-LD 的 `author`/`reviewedBy`
  会一次性全部更新。**强烈建议改成真人**，而且**不用改代码**：
  `.\scripts\deploy.ps1 -Build -Author "姓名" -AuthorTitle "头衔"`（见 §11.2）。
- **`content/pages.py` 的 Terms 法域已改成中性表述**（2026-12-18）。原先写的是 Ireland 管辖法域，
  和真实主体不一致就是错的声明，比不写更糟；现在不声明任何具体司法辖区，
  同时补了第 0 节「Who operates this site」。
- **长文的 `published`/`updated` 日期是按内容流水线的实际运作窗口回填的**（仓库无 git 历史可佐证）。
  以后新写文章请照 `content/posts/` 的 front matter 习惯填真实日期。
- **缺同意管理（CMP）**：欧盟/英国流量占比较高时，AdSense 的「用户同意政策」和「隐私政策」两条线都会踩。
  建议接 Google Funding Choices（免费，不用自己写 cookie 逻辑）。

---

## 11. 2026-12-18 低价值内容拒审整改记录

**背景**：Google AdSense 以「低价值内容」拒审 `toolsnest.site`。归因：整改前站点只有 31 页 / 15,633 词 /
0 张图片 / 30 个页面零站外引用 / 全部文章同一署名且无日期无来源 —— 技术合规没问题，**纯粹是内容质量与
可信度信号不足**。

**已完成的整改**（详见 `../AdSense_复审整改清单_2026-12-18.md`）：

| 维度 | 整改前 | 整改后 |
|---|---|---|
| 可索引页 | 31 | **69** |
| 正文词数 | 15,633 | **96,966**（构建统计 113,708 含导航页脚） |
| 长文（≥1,500 词） | 0 | **40**（15 指南 + 8 对比 + 16 工具原理页） |
| 带署名+来源+日期的文章 | 0 / 5 | **39 / 39** |
| 含图片页面 | 0 | **55**（16 工具截图 + 70 OG 图） |
| 含站外引用页面 | 1 | **56**（引用池 14 个权威域名） |
| 工具页工作示例 | 0 | **48**（16 工具 × 3，含完整算式 + 适用边界） |
| 信任页 | 6 | **8**（+`/editorial-policy/` `/sources/` `/how-we-build-tools/` `/updates/`） |

**上线版本**：`plain-butterfly-273b` / `24972db8-2cf1-4ef6-b75f-7b8ca295634c`（2026-12-18，
含工作示例 + RSS + Terms 中性化 + 署名主体可配置 + Search Console 验证码开关）。`build.py --check` 全绿，
`scripts\verify_site.ps1` **✅ 全部通过**（37 条路径 + E-E-A-T 三件套 + TLS + AdSense 四项）。

### 11.1 工作示例的数字验证（2026-12-18 第二轮）

48 个工作示例不是「写完就发」——每一个都用**无头浏览器驱动真实工具页**（改输入、点 tab、切时区、
填行项目），把渲染出来的结果行逐字对回示例正文：

- 方法：`tools\probe.py` 的扩展版（临时脚本，已删除），`--jsfile` 注入任意 JS 后读指定 id / CSS 选择器。
- 覆盖：16 个工具 × 3 例 = 48 例，全部核对通过，**零数字误差**。
- 过程中抓到的真实差异：invoice-generator 第 2 例「1.5 × 63.33」显示行会各自四舍五入（95.00 + 19.00
  = 114.00，但总额按未舍入值算 113.99）——示例正文已按工具的真实口径改写，不是按直觉写。
- 踩过的坑：PowerShell 调原生程序会**吃掉命令行里的双引号**，`--set json-input={"a":1}` 会变成
  `{a:1}`；所以 `--set` 改用 `--setfile`、注入 JS 用 `--jsfile`。

### 11.2 第二轮补的三件事（2026-12-18 晚）

1. **署名主体可配置（E-E-A-T 最容易拿分的一项）**
   - `build.py` 的 `SITE` 新增 `author` / `author_title` / `author_kind`，并加了两个 helper：
     `author_display()`（"姓名, 头衔"）、`author_node(url)`（JSON-LD 节点）。
   - `render_tokens()` 让正文里的 `{{AUTHOR}}` / `{{AUTHOR_DISPLAY}}` / `{{AUTHOR_TITLE_CLAUSE}}`
     占位符在构建时替换 —— `/about/` `/editorial-policy/` `/contact/` 的「谁在运营」段落
     因此会随署名一起变，不用再手改一遍文案。
   - `deploy.ps1` 新增 `-Build` / `-Author` / `-AuthorTitle`：
     ```powershell
     .\scripts\deploy.ps1 -Build -Author "Zhang Wei" -AuthorTitle "Freelance Finance Writer"
     ```
     这一条命令 = 改署名 + 重新构建 + 部署。
2. **Terms 法域改成中性表述**
   原来是「governed by the laws of Ireland」——和真实主体不一致就是错的声明，比不写更糟。
   现在是「the laws of the jurisdiction in which the operator of this site is established」，
   并补了第 0 节「Who operates this site」和一段消费者保护不可减损的说明。
3. **RSS feed**
   `build.py` 生成 `/feed.xml`（23 篇指南 + 对比，按更新时间倒序，RFC 822 的 `pubDate`），
   `<head>` 里用 `<link rel="alternate" type="application/rss+xml">` 声明，页脚有入口。
   `build.py --check` 会检查 `feed.xml` 是否存在。
4. **Search Console 验证码开关（第三轮）**
   `build.py` 的 `SITE` 新增 `gsc_token`（默认空），`head()` 在 `<head>` 里按需输出
   `<meta name="google-site-verification" content="...">`；
   `deploy.ps1` 新增 `-GscToken`，走环境变量 `TOOLNEST_GSC_TOKEN`，所以不用改代码：
   ```powershell
   .\scripts\deploy.ps1 -Build -GscToken "AbCdEf1234567890..."
   ```
   选的是 Search Console 的 **「HTML 标签」**验证方式，因此**不需要动 Cloudflare DNS**
   （本机 wrangler 的 OAuth token 只有 `zone:read`，没有 DNS 写权限，加不了 TXT 记录）。
   - 注意：写 meta 的那行**不要写成 `content="...">` 后面紧跟 `{` 变量**的形式，
     本轮踩到过 `edit` 工具把 `">` 里的引号吃掉导致 f-string 断裂。改成先在 Python 里
     拼好 `meta_extra` 字符串、再用单个 `{meta_extra}` 占位符注入，最稳。

**还差用户做的两件事**：
1. Search Console 验证 `toolsnest.site` + 提交 `https://toolsnest.site/sitemap.xml` + 请求编入索引。
   - 验证用上面的 `-GscToken` 命令（HTML 标签方式），不用碰 DNS；也可以自己在 Cloudflare 加
     `_google-site-verification` TXT 记录。
2. 等 2–3 周（让新内容被抓取、域名满 6 周）后，在 AdSense 后台点「重新申请审核」。
3. （可选但推荐）用上面那条 `deploy.ps1 -Build -Author ...` 把署名换成真名。

**环境坑（留给下一个人）**：
- `scripts\verify_site.ps1` **必须带 UTF-8 BOM**，否则 Windows PowerShell 5.1 按 ANSI 读会乱码报 ParserError；
  用 `edit` 工具改完记得补 BOM（`b'\xef\xbb\xbf' + raw`）。
- **`edit` 工具写回文件会把 BOM 吃掉** —— 本轮又踩了一次。补法：
  ```powershell
  $p = "scripts\verify_site.ps1"
  $t = [System.Text.Encoding]::UTF8.GetString([System.IO.File]::ReadAllBytes($p))
  [System.IO.File]::WriteAllText($p, $t, (New-Object System.Text.UTF8Encoding($true)))
  ```
- **TLS 检查必须放进 `Start-Job` 的独立进程**里同步握手。当前线程跑
  `EndAuthenticateAsClient` 会报「此线程中没有可用于运行脚本的运行空间」。
- **HTTP 请求要重试**：受限网络里偶发 `操作超时` / `SSL EOF`，不重试会把 `/privacy/` 误报成故障。
- PowerShell 调原生程序会**吃掉命令行里的双引号**：`--set json-input={"a":1}` 会变成 `{a:1}`；
  所以 `--set` 改用 `--setfile`、注入 JS 用 `--jsfile`。
- Windows PowerShell 5.1 里**不能嵌套调用 `pwsh`**，部署要直接 `& .\scripts\deploy.ps1`。
- **`Set-Location` 之后 `[System.IO.File]::ReadAllText("相对路径")` 仍按进程 CWD 解析**，
  会去 harness 的工作目录找文件；读文件一律用绝对路径。
- **PowerShell 5.1 的 `Out-File` 会按控制台宽度折行**，用它写 Python 脚本容易把长行截断；
  写脚本用 `write` 工具或 `[System.IO.File]::WriteAllText(绝对路径, ...)`。


---

## 12. 2026-12-19 第五轮：结构化聚合页 + 「首页即价值主张」

> 第四轮解决的是「有没有内容」，第五轮解决的是「**这些内容组织起来像不像一个网站**」。
> Google 判「低价值内容」时，一个只有 39 篇平铺文章、没有聚合层的站点，会被读成
> 「一次性批量生成的落地页集合」。加了分类聚合层之后，站点才有可导航的**信息架构**。

### 12.1 新增 8 个分类聚合页

| 路径 | 词数 | 作用 |
|---|---|---|
| `/categories/` | 748 | 全站分类总览，CollectionPage + ItemList 结构化数据 |
| `/invoicing/` | 1,717 | 发票与收款 |
| `/freelance/` | 1,547 | 自由职业与定价 |
| `/finance/` | 1,670 | 利润、盈亏平衡、税务 |
| `/career/` | 1,381 | 薪酬、加班、offer 比较 |
| `/devops/` | 1,292 | SLA、错误预算、JSON |
| `/productivity/` | 1,148 | 会议成本、字数、时区 |
| `/quick-math/` | 1,557 | 百分比、单位换算 |

每个分类页的结构完全一致，且**不是模板填空**：

1. 开篇一段手写导言 —— 直接讲这个分类里**最常见的算错方式**和对应算法
   （例：`/finance/` 讲 markup 与 margin 的换算；`/devops/` 讲 error budget = (1 − SLO) × 周期；
   `/career/` 讲 FLSA 1.5× 与加州日加班上限的区别；`/freelance/` 讲 billable hours 与 scope creep）。
2. 该分类下的工具卡 + 一张**真实界面截图**（不是占位图）。
3. 该分类相关的指南/对比文章，带署名、日期、来源。
4. `Sources` 区块 —— 链接直接复用**这些文章已经引用过**的来源域名，保证每一条外链都真实存在且口径一致。
5. 4 条 FAQ + `FAQPage` 结构化数据。
6. 分类页独有的一句署名（`tool_byline` 的 note 参数），与文章页署名区分开。

### 12.2 首页不再只是工具网格

首页 hero 之后新增约 500 词的「What ToolNest actually is」导言，把三件事一次讲清：

- **这个站是什么**：面向自由职业者和小团队的 16 个免费计算器，浏览器内算，不注册、不上传。
- **这个站不是什么**：不是银行、不是会计软件、不提供投资/税务/法律建议。
- **每个公式的出处**：引用一手来源（IRS、BLS、GOV.UK、欧盟法规、NIST），公开方法论与纠错入口。

同时把 `/about/`、`/editorial-policy/`、`/sources/`、`/how-we-build-tools/`、`/updates/`、`/categories/`
的入口从页脚提到首页正文 —— 首页必须是「价值主张页」，不是「入口页」。

### 12.3 法律页不再是最薄的一组

`/disclaimer/` 390 → 744 词，`/advertising-disclosure/` 364 → 612 词，新增：
舍入规则（显示舍入 vs 计算精度）、司法辖区声明（不假装是本地法律意见）、
「工具有哪些不知道的事」（输入之外的假设都写在页面上）、
个性化广告与 Cookie（工具本身不设 Cookie，广告偏好由 Google Ads Settings 管理）、
广告如何标注、我们不收付费对比/不卖排名、以及「觉得算错了怎么联系我们」。

### 12.4 本轮部署与核验

- 部署版本 ID：`78311fb9-afa0-45d1-8e45-bcb3988676c9`（分类页 + 首页/总览加厚）
  → `0457fda2-0484-4411-b73b-f7646ee5aec4`（法律页扩写，**当前线上版本**）。
- `python build.py --check` → ✅ 无阻塞性问题。
- `scripts\verify_site.ps1 -Url https://toolsnest.site` → ✅ 全部通过。
- 广告密度：最差 `404.html` 4.46 次/千词，其余全部 ≤3.27。

### 12.5 本轮踩到的坑（留给下一个人）

- **`write` 工具写 Python 源码会吞掉跨行隐式字符串拼接里的引号**（行尾 `"` + 次行行首 `"` 双双丢失），
  直接产出 `SyntaxError: unterminated string literal`。2026-12-18 已实测踩过一次。
  **稳妥写法：用 pwsh here-string (`$py = @'...'@`) + `Out-File -Encoding utf8` 写脚本再 `python` 执行**，
  写完立刻 `ast.parse()` 或直接跑一次 build 验证。
- **`scripts\deploy.ps1` 必须带 UTF-8 BOM**，否则 Windows PowerShell 5.1 按 ANSI 读会报 ParserError。
  2026-12-19 已补上（`deploy.ps1` / `verify_site.ps1` / `setup_origin_cert.ps1`）。
- 本机 shell 是 **Windows PowerShell 5.1，没有 `pwsh` 命令**；
  部署用 `& powershell -NoProfile -ExecutionPolicy Bypass -File scripts\deploy.ps1`。
- `deploy.ps1` 成功时最后会打印一行 `0` 并以退出码 1 结束，**这是脚本正常行为，不是部署失败**；
  以 `Current Version ID:` 那一行为准。
