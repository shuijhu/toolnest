<#
  Cloudflare 部署脚本（静态站，dist/ 即发布目录）

  两个部署目标（都在 Cloudflare 上）：
    1) Workers 静态资源 —— plain-butterfly-273b，自定义域名 https://toolsnest.site  ← 生产站
    2) Pages            —— toolnest，https://toolnest-4qq.pages.dev              ← 备用镜像

  用法：
    # 首次：登录（设备码流程，不需要 localhost 回调，不会超时）
    pnpm dlx wrangler login --device
    # 之后：每次改完代码部署（Worker = 生产站）
    pwsh -File scripts\deploy.ps1
    # 同时把同一份构建同步到 Pages 镜像
    pwsh -File scripts\deploy.ps1 -MirrorPages
    # 换署名主体并一次搞定「构建 + 部署」（不用改代码）
    pwsh -File scripts\deploy.ps1 -Build -Author "Zhang Wei" -AuthorTitle "Freelance Finance Writer"

  认证方式二选一：
    1) 交互登录（推荐）：pnpm dlx wrangler login --device
       设备码 5 分钟有效；若超时，重新跑一次拿新码即可。
    2) API Token（适合自动化 / CI）：
       在 Cloudflare 控制台 → My Profile → API Tokens → Create Token
       勾选 "Account → Workers Scripts: Edit" + "Account Settings: Read"，然后
       $env:CLOUDFLARE_API_TOKEN = "你的 token"
#>
param(
  [string]$Dist = "dist",
  [switch]$MirrorPages,
  [string]$PagesProject = "toolnest",
  [string]$Branch = "main",
  [string]$Author = "",
  [string]$AuthorTitle = "",
  [string]$GscToken = "",
  [string]$GscFile = "",
  [string]$ConsentFile = "",
  [switch]$Build
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$distPath = Join-Path $root $Dist

if (-not (Test-Path $distPath)) {
  throw "找不到发布目录 $distPath —— 请先运行： python build.py"
}

# ---- 署名主体：构建前用环境变量覆盖 build.py 的 SITE['author'] ----
# 不改代码就能换署名；换了之后页面署名、meta author、Article JSON-LD
# （Person + jobTitle）和 /about/、/editorial-policy/、/contact/ 一起更新。
if ($Author) {
  $env:TOOLNEST_AUTHOR = $Author
  Write-Host "▶ 署名主体设为： $Author" -ForegroundColor Cyan
}
if ($AuthorTitle) {
  $env:TOOLNEST_AUTHOR_TITLE = $AuthorTitle
  Write-Host "▶ 头衔设为： $AuthorTitle" -ForegroundColor Cyan
}
if ($GscToken) {
  $env:TOOLNEST_GSC_TOKEN = $GscToken
  Write-Host "▶ Search Console 验证码已设置： $GscToken" -ForegroundColor Cyan
}
# ---- Search Console「文件」验证方式：把 Google 给的 .html 丢到 static/ 根目录 ----
# Google 会给一个 googleXXXX.html；复制进 static\ 后构建会原样发布到站点根目录，
# 也就是 https://toolsnest.site/googleXXXX.html —— 不用改任何代码。
if ($GscFile) {
  if (-not (Test-Path $GscFile)) { throw "找不到 Search Console 验证文件： $GscFile" }
  $leaf = Split-Path -Leaf $GscFile
  if ($leaf -notmatch '^google.*\.html$') {
    Write-Host "⚠️  文件名 $leaf 不像 Google 的验证文件（通常形如 google1234abcd.html），仍然按原名发布。" -ForegroundColor Yellow
  }
  $staticDir = Join-Path $root "static"
  if (-not (Test-Path $staticDir)) { New-Item -ItemType Directory -Path $staticDir -Force | Out-Null }
  Copy-Item $GscFile (Join-Path $staticDir $leaf) -Force
  Write-Host "▶ Search Console 验证文件已就位： https://toolsnest.site/$leaf" -ForegroundColor Cyan
}
# ---- Cookie 同意：AdSense 后台生成的 Consent Message 代码 ----
# 存到 content\consent_message.html，构建时原样插进 <head>（在 adsense 脚本之前）。
if ($ConsentFile) {
  if (-not (Test-Path $ConsentFile)) { throw "找不到同意信息文件： $ConsentFile" }
  $target = Join-Path $root "content\consent_message.html"
  Copy-Item $ConsentFile $target -Force
  Write-Host "▶ Cookie 同意代码已写入： $target" -ForegroundColor Cyan
}
if ($Build -or $Author -or $AuthorTitle -or $GscToken -or $GscFile -or $ConsentFile) {
  Write-Host "▶ 构建静态站…" -ForegroundColor Cyan
  Push-Location $root
  try {
    # 示意图必须先于构建生成：tools/diagrams.py 会从 content/ 现场把计数算出来再画，
    # 图里的数字跟站上真实内容因此永远一致。build.py --check 会校验 15 张图都在。
    & python tools\diagrams.py --out static/img/diagrams
    if ($LASTEXITCODE -ne 0) { throw "示意图生成失败（exit=$LASTEXITCODE）" }
    & python build.py
  }
  finally { Pop-Location }
  if ($LASTEXITCODE -ne 0) { throw "构建失败（exit=$LASTEXITCODE）" }
}

$node = "C:\Users\LL\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe"
$pnpm = "C:\Users\LL\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\pnpm\bin\pnpm.mjs"
if (-not (Test-Path $node)) { throw "找不到 Node 运行时： $node" }

function Invoke-Wrangler {
  param([string[]]$WranglerArgs)
  # wrangler 会把提示写到 stderr（例如代理警告），在 $ErrorActionPreference=Stop 下
  # 会被 PowerShell 当成错误终止。这里临时放宽，只按退出码判断成败。
  $prev = $ErrorActionPreference
  $ErrorActionPreference = "Continue"
  try {
    & $node $pnpm dlx wrangler@latest @WranglerArgs
    $code = $LASTEXITCODE
  }
  finally {
    $ErrorActionPreference = $prev
  }
  if ($code -ne 0) { throw "wrangler 执行失败（exit=$code）： $($WranglerArgs -join ' ')" }
  return $code
}

Push-Location $root
try {
  Write-Host "▶ 检查 wrangler 登录状态…" -ForegroundColor Cyan
  Invoke-Wrangler @("whoami")

  # ---- 生产站：Workers 静态资源（wrangler.toml 里 name + [assets].directory）----
  Write-Host "▶ 发布 $distPath 到 Worker（生产域名 https://toolsnest.site）…" -ForegroundColor Cyan
  Invoke-Wrangler @("deploy")

  # ---- 备用镜像：Pages（项目不在本账号 / 已不存在时只警告，不算失败）----
  if ($MirrorPages) {
    Write-Host "▶ 同步一份到 Pages 项目 $PagesProject（https://$PagesProject.pages.dev）…" -ForegroundColor Cyan
    $prev = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
      & $node $pnpm dlx wrangler@latest pages deploy $distPath --project-name $PagesProject --branch $Branch
      $pagesCode = $LASTEXITCODE
    }
    catch { $pagesCode = 1 }
    finally { $ErrorActionPreference = $prev }

    if ($pagesCode -ne 0) {
      Write-Host "⚠️  Pages 镜像失败（exit=$pagesCode）：本账号里没有名为 '$PagesProject' 的 Pages 项目。" -ForegroundColor Yellow
      Write-Host "    生产站 https://toolsnest.site（Worker）已发布成功，不受影响。" -ForegroundColor Yellow
      Write-Host "    需要镜像时先建项目： wrangler pages project create $PagesProject" -ForegroundColor Yellow
    }
  }
}
finally {
  Pop-Location
}

Write-Host ""
Write-Host "✅ 部署完成。接下来：" -ForegroundColor Green
Write-Host "   1. 打开 https://toolsnest.site/ads.txt 确认返回 4 行发布方声明"
Write-Host "   2. 打开 https://toolsnest.site/sitemap.xml 确认 URL 已换成 toolsnest.site"
Write-Host "   3. Search Console 验证 toolsnest.site 并提交 https://toolsnest.site/sitemap.xml"
Write-Host "   4. AdSense 后台确认站点状态=就绪 且 自动广告已开启（广告单元 ID 已写进 build.py）"
Write-Host "   5. 自检： pwsh -File scripts\verify_site.ps1 -Url https://toolsnest.site"

# 显式退出码：wrangler 的代理警告会写到 stderr，Windows PowerShell 可能因此
# 把整个脚本判成非 0。部署其实已经成功，这里固定返回 0 让调用方能可靠判断。
exit 0
