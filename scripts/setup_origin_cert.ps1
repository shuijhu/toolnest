<#
  源站免费证书 + 自动续期（Windows）

  ⚠️ 本项目部署在 Cloudflare Pages，**不需要这个脚本**：
     Pages 的边缘证书由 Cloudflare 自动签发、自动续期，签入即用，不需要任何操作。
     本脚本用于「以后把站点迁到自己的 VPS / 源站直连」的情况。

  原理：Let's Encrypt 证书 + Cloudflare DNS-01 验证 + Windows 计划任务每日续期
  前提：域名的 NS 已指向 Cloudflare，且已创建 API Token（Zone:Read + DNS:Edit）

  用法（需要管理员 PowerShell）：
    pwsh -File scripts\setup_origin_cert.ps1 -Domain toolsnest.site -Email hello@toolsnest.site -CfToken <TOKEN>
#>
param(
  [Parameter(Mandatory = $true)][string]$Domain,
  [string]$Email = "hello@toolsnest.site",
  [Parameter(Mandatory = $true)][string]$CfToken,
  [string]$CertName = "toolnest"
)

$ErrorActionPreference = "Stop"

$python = "C:\Users\LL\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
if (-not (Test-Path $python)) { $python = (Get-Command python -ErrorAction SilentlyContinue).Source }
if (-not $python) { throw "找不到 Python 解释器" }

Write-Host "▶ 安装 certbot 与 Cloudflare DNS 插件…" -ForegroundColor Cyan
& $python -m pip install --upgrade certbot certbot-dns-cloudflare
if ($LASTEXITCODE -ne 0) { throw "certbot 安装失败" }

$credDir = Join-Path $env:ProgramData "toolnest-certbot"
if (-not (Test-Path $credDir)) { New-Item -ItemType Directory -Path $credDir | Out-Null }
$credFile = Join-Path $credDir "cloudflare.ini"
Set-Content -Path $credFile -Value "dns_cloudflare_api_token = $CfToken" -Encoding UTF8
# 收紧 ACL：只允许当前用户与 SYSTEM 读取
icacls $credFile /inheritance:r /grant:r "$env:USERNAME:(R)" "SYSTEM:(R)" | Out-Null
Write-Host "  凭据文件： $credFile（仅本机可读）" -ForegroundColor DarkGray

Write-Host "▶ 申请证书（DNS-01 验证，不依赖端口 80）…" -ForegroundColor Cyan
& $python -m certbot certonly `
  --dns-cloudflare `
  --dns-cloudflare-credentials $credFile `
  --agree-tos `
  --non-interactive `
  -m $Email `
  -d $Domain `
  --cert-name $CertName
if ($LASTEXITCODE -ne 0) { throw "证书签发失败：请检查 API Token 权限与域名 NS 是否已指向 Cloudflare" }

Write-Host "▶ 测试自动续期（dry-run）…" -ForegroundColor Cyan
& $python -m certbot renew --cert-name $CertName --dry-run
if ($LASTEXITCODE -ne 0) { throw "续期演练失败，请勿继续创建计划任务" }

Write-Host "▶ 创建每日自动续期计划任务…" -ForegroundColor Cyan
$taskName = "ToolNest-CertRenew"
$action = "`"$python`" -m certbot renew --cert-name $CertName --quiet --no-random-sleep-on-renew"
try {
  Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue
  $action2 = New-ScheduledTaskAction -Execute $python -Argument "-m certbot renew --cert-name $CertName --quiet --no-random-sleep-on-renew"
  $trigger = New-ScheduledTaskTrigger -Daily -At 3:30am
  $principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -RunLevel Highest
  Register-ScheduledTask -TaskName $taskName -Action $action2 -Trigger $trigger -Principal $principal -Force | Out-Null
  Write-Host "  计划任务已创建： $taskName（每天 03:30 续期）" -ForegroundColor Green
} catch {
  Write-Host "  创建计划任务失败，请用管理员权限重跑；或手动执行：" -ForegroundColor Yellow
  Write-Host "    $action" -ForegroundColor Yellow
}

$certPath = Join-Path $root ""
$live = & $python -m certbot certificates 2>$null | Select-String "Certificate Path"
Write-Host ""
Write-Host "✅ 完成。证书位置：" -ForegroundColor Green
& $python -m certbot certificates
