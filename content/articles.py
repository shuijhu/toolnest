"""旧 HTML 文章库（已全部迁移，保留仅为兼容 import）。

这 5 篇早期文章原来是手写 HTML 存在这里的：没有来源引用、没有署名、没有 FAQ，
正是 AdSense 判定「低价值内容」时最典型的样貌。它们现在都以 Markdown 重写并放在
`content/posts/` 下：

| slug                            | 新文件（Markdown）                                 |
|---------------------------------|----------------------------------------------------|
| freelance-rate-guide            | content/posts/freelance-rate-guide.md              |
| invoice-anatomy-guide           | content/posts/invoice-anatomy-guide.md             |
| sla-error-budget-guide          | content/posts/sla-error-budget-guide.md            |
| hourly-rate-vs-fixed-price      | content/posts/hourly-rate-vs-fixed-price.md        |
| invoice-generator-vs-spreadsheet| content/posts/invoice-generator-vs-spreadsheet.md  |

正文一律从 content/posts/ 读取，这里不再保留任何 HTML 正文——同一篇文章存在两份
不同实现，一份带来源、一份不带，对搜索引擎来说是重复内容。

build.py 仍然 `from articles import ARTICLES, GUIDES`，所以这两个名字要留着；
新的文章请一律写进 content/posts/*.md。
"""

ARTICLES: list[dict] = []
GUIDES: list[dict] = []
