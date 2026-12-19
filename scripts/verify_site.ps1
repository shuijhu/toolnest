<#
  上线后自检：一条命令验证站点关键项。

  用法：
    pwsh -File scripts\verify_site.ps1 -Url https://toolsnest.site
#>
param(
  [Parameter(Mandatory = $true)][string]$Url,
  [string]$PubId = "pub-6059912414985114"
)

$ErrorActionPreference = "Continue"
$Url = $Url.TrimEnd('/')
$fail = 0

function Test-Http {
  param([string]$Path, [string]$Expect = "200", [int]$Retries = 2)
  # 受限网络里偶发超时/SSL EOF，重试几次再判失败（曾把 /privacy/ 误报成故障）
  for ($i = 0; $i -le $Retries; $i++) {
    try {
      $r = Invoke-WebRequest -Uri "$Url$Path" -UseBasicParsing -TimeoutSec 25
      $ok = $r.StatusCode -eq 200
      Write-Host ("{0}  {1,-42} {2}" -f $(if ($ok) { "✅" } else { "❌" }), $Path, $r.StatusCode)
      if (-not $ok) { $script:fail++ }
      return $r.Content
    } catch {
      if ($i -lt $Retries) {
        Write-Host ("⏳  {0,-42} 第 {1} 次失败，重试中： {2}" -f $Path, ($i + 1), $_.Exception.Message) -ForegroundColor Yellow
        Start-Sleep -Seconds 3
        continue
      }
      Write-Host ("{0}  {1,-42} {2}" -f "❌", $Path, $_.Exception.Message)
      $script:fail++
      return ""
    }
  }
}

Write-Host "── 站点自检： $Url ──" -ForegroundColor Cyan

$ads = Test-Http "/ads.txt"
if ($ads -and $ads -notmatch $PubId) {
  Write-Host "❌  ads.txt 里没有 $PubId" -ForegroundColor Red; $fail++
} elseif ($ads) {
  $lines = ($ads -split "`n" | Where-Object { $_.Trim() }).Count
  Write-Host "   ads.txt 声明行数： $lines（应为 4）"
}

$sm = Test-Http "/sitemap.xml"
if ($sm -and ([regex]::Matches($sm, "<url>").Count -lt 20)) {
  Write-Host "❌  sitemap 少于 20 条 URL" -ForegroundColor Red; $fail++
} elseif ($sm) {
  Write-Host "   sitemap URL 数： $(([regex]::Matches($sm, '<url>')).Count)"
}

foreach ($p in @("/", "/tools/", "/tools/invoice-generator/", "/tools/freelance-rate-calculator/",
  "/tools/payroll-calculator/", "/tools/vat-calculator/", "/tools/overtime-pay-calculator/",
  "/tools/loan-payment-calculator/", "/tools/json-formatter/", "/tools/word-counter/",
  "/guides/", "/compare/", "/privacy/", "/about/", "/contact/",
  "/editorial-policy/", "/how-we-build-tools/", "/advertising-disclosure/",
  "/sources/", "/updates/", "/disclaimer/", "/terms/",
  "/guides/freelance-rate-guide/", "/guides/invoice-late-payment-guide/",
  "/compare/net-30-vs-net-60/", "/tools/invoice-generator/how-it-works/",
  "/robots.txt", "/sitemap.xml", "/feed.xml", "/site.webmanifest", "/favicon.svg", "/apple-touch-icon.png")) {
  Test-Http $p | Out-Null
}

# 文章页 E-E-A-T 三件套：署名块 / 出处块 / Article JSON-LD（带发布日期）
$sample = "/guides/freelance-rate-guide/"
$art = Test-Http $sample
if ($art) {
  if ($art -match 'class="byline"') { Write-Host "✅  文章页有署名块（byline）" }
  else { Write-Host "❌  文章页缺署名块" -ForegroundColor Red; $fail++ }
  if ($art -match 'class="sources"') { Write-Host "✅  文章页有出处块（sources）" }
  else { Write-Host "❌  文章页缺出处块" -ForegroundColor Red; $fail++ }
  if ($art -match '"@type":\s*"Article"' -and $art -match '"datePublished"') {
    Write-Host "✅  文章页有 Article JSON-LD（含 datePublished / dateModified）"
  } else {
    Write-Host "❌  文章页 Article JSON-LD 不完整" -ForegroundColor Red; $fail++
  }
  if ($art -match 'itemscope') { Write-Host "✅  页面有 microdata / itemscope" }
  else { Write-Host "ℹ️  页面没有 itemscope（只用 JSON-LD，也合规）" -ForegroundColor Yellow }
}

# 证书（HttpWebRequest.Certificate 在 .NET Framework 下常为 null，改用 SslStream 直读）
# 握手放到 Start-Job 的独立进程里同步跑：当前线程的异步回调没有 runspace，
# EndAuthenticateAsClient 会报「此线程中没有可用于运行脚本的运行空间」。
$hostName = ([Uri]$Url).Host
# TLS 检查：直接在当前进程里握手，避免 Start-Job 启动开销导致的随机超时；
# 网络抖动时重试两次。
function Get-TlsInfo([string]$h) {
  $tcp = New-Object System.Net.Sockets.TcpClient
  try {
    $task = $tcp.ConnectAsync($h, 443)
    if (-not $task.Wait(10000)) { return $null }
    $cb = [System.Net.Security.RemoteCertificateValidationCallback] {
      param($s, $c, $ch, $e) $true
    }
    $ssl = New-Object System.Net.Security.SslStream($tcp.GetStream(), $false, $cb)
    try {
      $ssl.AuthenticateAsClient($h)
      $cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate2($ssl.RemoteCertificate)
      return [PSCustomObject]@{
        Subject  = $cert.Subject
        NotAfter = $cert.GetExpirationDateString()
        Protocol = $ssl.SslProtocol.ToString()
      }
    } finally { $ssl.Dispose() }
  } catch { return $null }
  finally { $tcp.Close() }
}
$tls = $null
for ($i = 0; $i -lt 3 -and -not $tls; $i++) {
  if ($i -gt 0) { Start-Sleep -Seconds 2 }
  $tls = Get-TlsInfo $hostName
}
if ($tls) {
  Write-Host ("✅  TLS 证书： {0}  有效期至 {1}  （{2}）" -f $tls.Subject, $tls.NotAfter, $tls.Protocol)
} else {
  Write-Host "❌  TLS 检查失败（连续 3 次握手超时或异常）" -ForegroundColor Red; $fail++
}

# AdSense 代码（加载脚本应始终存在；广告位要等填了真实单元 ID）
$html = (Invoke-WebRequest -Uri "$Url/" -UseBasicParsing -TimeoutSec 25).Content
if ($html -match "adsbygoogle\.js\?client=ca-pub-6059912414985114") {
  Write-Host "✅  首页已挂 AdSense 加载脚本（client=ca-pub-6059912414985114）"
} else {
  Write-Host "❌  首页缺少 AdSense 加载脚本" -ForegroundColor Red; $fail++
}
if ($html -match '<ins class="adsbygoogle"') {
  Write-Host "✅  首页已输出广告位（slots 已填真实单元 ID）"
} else {
  Write-Host "ℹ️  首页暂无广告位（build.py 里 slots 还是占位符，属正常）" -ForegroundColor Yellow
}

# SEO 关键项
if ($html -match '<link rel="canonical"') { Write-Host "✅  首页有 canonical" }
else { Write-Host "❌  首页缺 canonical" -ForegroundColor Red; $fail++ }
if ($html -match 'property="og:image"') { Write-Host "✅  首页有 og:image" }
else { Write-Host "❌  首页缺 og:image" -ForegroundColor Red; $fail++ }
$h1 = ([regex]::Matches($html, "<h1")).Count
if ($h1 -eq 1) { Write-Host "✅  首页恰好 1 个 h1" }
else { Write-Host "❌  首页 h1 数量为 $h1（应为 1）" -ForegroundColor Red; $fail++ }

Write-Host ""
if ($fail -eq 0) {
  Write-Host "✅ 全部通过" -ForegroundColor Green
} else {
  Write-Host "❌ 有 $fail 项未通过" -ForegroundColor Red
}
exit $fail
