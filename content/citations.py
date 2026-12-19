"""已核验的引用来源池（2026-12-18 逐条 HTTP 200 核验）。

用途
----
文章的 :::sources 块只允许从这里取链接。原因很实际：**指向 404 页的「权威引用」
比没有引用更糟** —— 它会让审稿人一眼看出内容是拼凑的，没有真正打开过原始资料。

规则
----
1. 只从 SOURCES 里挑，不要自己编 URL。
2. 一篇文章至少 2 条、至多 5 条；宁少勿滥。
3. 正文里必须真的引用该来源（写清楚你从哪条内容推出的结论），不能只在末尾列名字。
4. 标注访问日期（本批核验日 2026-12-18）。

维护
----
URL 失效时，用 `python tools/check_sources.py` 重新核验并更新本文件。
"""

from __future__ import annotations

# 分组 → [(显示名, URL)]
SOURCES: dict[str, list[tuple[str, str]]] = {
    "tax-us": [
        ("IRS — Self-employment tax (Social Security and Medicare)", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
        ("IRS — Estimated taxes for self-employed", "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"),
        ("IRS — Recordkeeping requirements for business", "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
        ("IRS — Deducting business expenses", "https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses"),
        ("IRS — Standard mileage rates", "https://www.irs.gov/tax-professionals/standard-mileage-rates"),
        ("IRS — Apply for an Employer Identification Number (EIN)", "https://www.irs.gov/businesses/small-businesses-self-employed/apply-for-an-employer-identification-number-ein-online"),
        ("IRS — Form 1040, U.S. Individual Income Tax Return", "https://www.irs.gov/forms-pubs/about-form-1040"),
        ("IRS — Form W-9, Request for Taxpayer Identification Number", "https://www.irs.gov/forms-pubs/about-form-w-9"),
        ("IRS — Form 941, Employer's Quarterly Federal Tax Return", "https://www.irs.gov/forms-pubs/about-form-941"),
        ("IRS — Form 940, Employer's Annual Federal Tax Return", "https://www.irs.gov/forms-pubs/about-form-940"),
        ("IRS — Form W-4, Employee's Withholding Certificate", "https://www.irs.gov/forms-pubs/about-form-w-4"),
        ("IRS — Earned Income Tax Credit (EITC)", "https://www.irs.gov/credits-deductions/individuals/earned-income-tax-credit-eitc"),
        ("IRS — Independent contractor, or self-employed or employee?", "https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee"),
    ],
    "payroll": [
        ("IRS — Form 941, Employer's Quarterly Federal Tax Return", "https://www.irs.gov/forms-pubs/about-form-941"),
        ("IRS — Form 940, Employer's Annual Federal Tax Return", "https://www.irs.gov/forms-pubs/about-form-940"),
        ("IRS — Form W-4, Employee's Withholding Certificate", "https://www.irs.gov/forms-pubs/about-form-w-4"),
        ("IRS — Self-employment tax (Social Security and Medicare)", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
    ],
    "tax-intl": [
        ("GOV.UK — VAT (tax overview)", "https://www.gov.uk/browse/tax/vat"),
        ("GOV.UK — Income Tax", "https://www.gov.uk/browse/tax/income-tax"),
        ("GOV.UK — Starting a business and running it", "https://www.gov.uk/browse/business"),
        ("Your Europe — VAT rules for businesses", "https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm"),
        ("Your Europe — VAT rates across the EU", "https://europa.eu/youreurope/business/taxation/vat/index_en.htm"),
    ],
    "business-start": [
        ("U.S. Small Business Administration — Business Guide", "https://www.sba.gov/business-guide"),
        ("USA.gov — Business", "https://www.usa.gov/business"),
    ],
    "sre": [
        ("Google SRE Book — Service Level Objectives", "https://sre.google/sre-book/service-level-objectives/"),
        ("Google SRE Workbook — Implementing SLOs", "https://sre.google/workbook/implementing-slos/"),
        ("Google SRE Book — Monitoring Distributed Systems", "https://sre.google/sre-book/monitoring-distributed-systems/"),
        ("Google SRE Book — Handling Overload", "https://sre.google/sre-book/handling-overload/"),
        ("Google SRE Book — Postmortem Culture: Learning from Failure", "https://sre.google/sre-book/postmortem-culture/"),
        ("Google SRE Workbook — Alerting on SLOs", "https://sre.google/workbook/alerting-on-slos/"),
    ],
    "observability": [
        ("Prometheus — Overview", "https://prometheus.io/docs/introduction/overview/"),
        ("OpenTelemetry — Metrics", "https://opentelemetry.io/docs/concepts/signals/metrics/"),
        ("Grafana — Fundamentals", "https://grafana.com/docs/grafana/latest/fundamentals/"),
    ],
    "http-api": [
        ("RFC 9110 — HTTP Semantics", "https://www.rfc-editor.org/rfc/rfc9110.html"),
        ("RFC 7231 — Hypertext Transfer Protocol (HTTP/1.1): Semantics and Content", "https://www.rfc-editor.org/rfc/rfc7231.html"),
        ("RFC 6749 — The OAuth 2.0 Authorization Framework", "https://www.rfc-editor.org/rfc/rfc6749.html"),
        ("RFC 6585 — Additional HTTP Status Codes", "https://www.rfc-editor.org/rfc/rfc6585.html"),
        ("RFC 5322 — Internet Message Format (email headers)", "https://www.rfc-editor.org/rfc/rfc5322.html"),
        ("RFC 3339 — Date and Time on the Internet", "https://www.rfc-editor.org/rfc/rfc3339.html"),
        ("RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format", "https://www.rfc-editor.org/rfc/rfc8259.html"),
    ],
    "web-dev": [
        ("MDN — CORS", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS"),
        ("MDN — Using the Fetch API", "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch"),
        ("MDN — JSON.stringify()", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify"),
        ("MDN — ARIA alert role", "https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/alert_role"),
        ("MDN — CSS media queries", "https://developer.mozilla.org/en-US/docs/Web/CSS/@media"),
        ("MDN — Time zone (IANA)", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTimezoneOffset"),
        ("IANA — Time Zone Database", "https://www.iana.org/time-zones"),
    ],
    "contracts": [
        ("Cornell LII — Uniform Commercial Code § 9-302 (Scope of Article 9)", "https://www.law.cornell.edu/ucc/9/9-302"),
        ("Cornell LII — Uniform Commercial Code § 2-305 (Adequate Assent)", "https://www.law.cornell.edu/ucc/2/2-305"),
    ],
    "security": [
        ("NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide", "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
    ],
}

# 反查：URL → 显示名，写作校验用
URL_TO_LABEL = {url: label for group in SOURCES.values() for label, url in group}
