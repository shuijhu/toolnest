# Cookie 同意（AdSense Consent Message / Google Funding Choices）

## 这个文件是干什么的

Google AdSense 后台：**设置 → 隐私权设置 → Cookie 声明 → 隐私权消息**，在那里生成一段代码。
把那段代码**原样**存成 `content/consent_message.html`（不要改、不要转义、不要加解释文字），
`build.py` 会把它原封不动地插进每个页面的 `<head>`，位置在 AdSense 加载脚本**之前**
（Google 要求同意信号必须先于广告脚本生效）。

## 两种接入方式

**方式 A（推荐，一条命令）**

把 Google 给的代码存到任意位置，例如 `D:\PTJob\consent.html`，然后：

```powershell
cd D:\PTJob\en-toolnest
.\scripts\deploy.ps1 -Build -ConsentFile "D:\PTJob\consent.html"
```

脚本会把它复制到 `content\consent_message.html` → 重新构建 → 部署。

**方式 B（手动）**

直接把代码存成 `content\consent_message.html`，然后：

```powershell
cd D:\PTJob\en-toolnest
.\scripts\deploy.ps1 -Build
```

## 怎么确认生效

```powershell
python build.py --check
```

输出里如果有「Consent Message 出现在 AdSense 脚本之后」或「未注入 Consent Message 代码」，
说明有问题。全部正常时会显示 `✅ 没有阻塞性问题。`

线上确认：打开 <https://toolsnest.site/> → 查看源代码（Ctrl+U）→ 搜
`fundingchoicesmessages.google.com`，应该出现在 `adsbygoogle.js` **之前**。

## 注意

- 这个文件**不存在时**构建不输出任何同意相关代码（当前线上就是这种状态），
  所以在你把代码放进来之前，站点不会因为「缺 CMP」而报错。
- Google 给的片段里带 `nonce` 属性，**不要手动改**；每次重新生成要整段替换。
- 不要自己写同意横幅来替代这个：Google 明确要求走 AdSense 的 Consent Message 流程，
  自己写的 banner 不会向 Google 传递同意信号，审核时反而不算数。
