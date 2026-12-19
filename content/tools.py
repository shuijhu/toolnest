"""ToolNest 工具定义：每个工具包含页面文案、交互表单与计算说明。"""

from __future__ import annotations


def f(label: str, id_: str, kind: str = "text", ph: str = "", extra: str = "") -> str:
    """生成一个输入框。

    kind="number" 时，第四个参数既作为默认值（value）也作为占位符 ——
    否则计算器加载时输入框是空的，结果会显示成 0。
    """
    if kind == "number":
        attrs = f' value="{ph}" placeholder="{ph}"' if ph != "" else ""
    else:
        attrs = f' placeholder="{ph}"' if ph else ""
    return (
        f'<label class="field"><span class="field-label">{label}</span>'
        f'<input id="{id_}" type="{kind}"{attrs} {extra}></label>'
    )


def sf(label: str, id_: str, options: list[tuple[str, str]], value: str = "") -> str:
    opts = "".join(
        f'<option value="{v}"{" selected" if v == value else ""}>{t}</option>' for t, v in options
    )
    return (
        f'<label class="field"><span class="field-label">{label}</span>'
        f'<select id="{id_}">{opts}</select></label>'
    )


def area(label: str, id_: str, rows: int = 3, ph: str = "") -> str:
    return (
        f'<label class="field field--wide"><span class="field-label">{label}</span>'
        f'<textarea id="{id_}" rows="{rows}" placeholder="{ph}"></textarea></label>'
    )


def btn(label: str, id_: str, kind: str = "") -> str:
    cls = f"btn btn--{kind}" if kind else "btn"
    return f'<button type="button" class="{cls}" id="{id_}">{label}</button>'


TOOLS: list[dict] = [
    # ---------------------------------------------------------------- 1
    {
        "slug": "invoice-generator",
        "name": "Free Invoice Generator",
        "tagline": "Build a clean invoice with tax and discounts, then print or save it as a PDF.",
        "category": "invoicing",
        "description": (
            "Create a professional invoice in seconds. Add line items, apply a discount and tax, "
            "set payment terms, and export the result as a PDF you can send to a client. Everything "
            "runs in your browser, so your client details and rates never leave your device."
        ),
        "how_to": [
            "Fill in your business name, your client's name and the invoice number and dates.",
            "Add one line per service or product — a description, a quantity and a rate.",
            "Set the currency, tax rate and any discount you agreed with the client.",
            "Review the live invoice, then press <strong>Print / Save as PDF</strong> to export it.",
        ],
        "explain": (
            "<p>Subtotal is the sum of every line: <em>quantity × rate</em>. The discount is applied "
            "to the subtotal, and tax is then calculated on the discounted amount, which matches the "
            "order most tax authorities expect:</p>"
            "<p><code>taxable = subtotal − discount</code><br>"
            "<code>total due = taxable + taxable × tax rate</code></p>"
            "<p>Always show the tax as a separate line. Clients reconcile against their own books "
            "and a folded-in total slows their approval process down.</p>"
        ),
        "when": (
            "<p>Use this for one-off project work, retainers billed monthly, and any situation where "
            "the client needs a document they can file. If you bill for hours, run your hourly rate "
            "through the <a href=\"/tools/freelance-rate-calculator/\">freelance rate calculator</a> "
            "first so the line rate you type is the number you actually need.</p>"
        ),
        "faq": [
            (
                "Is this invoice generator really free?",
                "Yes. There is no account, no trial and no watermark. The invoice is generated in "
                "your browser, so there is nothing for us to store or charge for.",
            ),
            (
                "How do I save the invoice as a PDF?",
                "Press <em>Print / Save as PDF</em> and choose <em>Save as PDF</em> as the destination "
                "in your browser's print dialog. The print stylesheet hides the form and prints only "
                "the invoice.",
            ),
            (
                "What details should every invoice include?",
                "At minimum: your business name and contact details, the client's name and billing "
                "address, a unique invoice number, the issue date and due date, itemised work with "
                "rates, any discount, the tax rate, the total due, and your payment details.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="invoice-generator">
  <div class="tool-grid">
    <form class="tool-form" id="inv-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">From</h3>
        {f("Your name / business", "inv-from", "text", "Acme Studio")}
        {f("Email", "inv-email", "email", "billing@acme.studio")}
      </div>
      <div class="form-section">
        <h3 class="form-h">Bill to</h3>
        {f("Client name", "inv-client", "text", "Northwind Ltd")}
        {f("Billing address", "inv-address", "text", "27 Bridge Street, Dublin")}
      </div>
      <div class="form-section form-section--row">
        {f("Invoice #", "inv-number", "text", "INV-001")}
        {f("Issue date", "inv-date", "date")}
        {f("Due date", "inv-due", "date")}
      </div>
      <div class="form-section">
        <h3 class="form-h">Line items</h3>
        <table class="items" id="inv-items">
          <thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th></th></tr></thead>
          <tbody></tbody>
        </table>
        <button type="button" class="btn btn--small" id="inv-add">+ Add line</button>
      </div>
      <div class="form-section form-section--row">
        {sf("Currency", "inv-currency", [("USD", "USD"), ("EUR", "EUR"), ("GBP", "GBP"),
                                         ("CNY", "CNY"), ("CAD", "CAD"), ("AUD", "AUD")], "USD")}
        {f("Tax rate (%)", "inv-tax", "number", "0", 'min="0" step="0.1"')}
        {f("Discount", "inv-discount", "number", "0", 'min="0" step="0.01"')}
      </div>
      {area("Payment details / notes", "inv-notes", 2, "Bank transfer to IBAN … · Payment due within 14 days")}
    </form>

    <div class="tool-out">
      <div class="invoice" id="inv-preview">
        <div class="inv-head">
          <div>
            <div class="inv-from" id="inv-p-from">Your business</div>
            <div class="inv-muted" id="inv-p-email"></div>
          </div>
          <div class="inv-right">
            <div class="inv-title">INVOICE</div>
            <div class="inv-muted" id="inv-p-number"></div>
          </div>
        </div>
        <div class="inv-meta">
          <div><span class="inv-label">Billed to</span><div id="inv-p-client">Client</div><div class="inv-muted" id="inv-p-address"></div></div>
          <div><span class="inv-label">Issue date</span><div id="inv-p-date">—</div>
               <span class="inv-label">Due date</span><div id="inv-p-due">—</div></div>
        </div>
        <table class="inv-table">
          <thead><tr><th>Description</th><th class="num">Qty</th><th class="num">Rate</th><th class="num">Amount</th></tr></thead>
          <tbody id="inv-p-items"></tbody>
        </table>
        <div class="inv-totals">
          <div><span>Subtotal</span><b id="inv-p-subtotal">0.00</b></div>
          <div><span>Discount</span><b id="inv-p-discount">0.00</b></div>
          <div><span>Tax</span><b id="inv-p-tax">0.00</b></div>
          <div class="grand"><span>Total due</span><b id="inv-p-total">0.00</b></div>
        </div>
        <div class="inv-notes" id="inv-p-notes"></div>
      </div>
      <div class="tool-actions">
        {btn("Print / Save as PDF", "inv-print", "primary")}
        {btn("Reset", "inv-reset", "ghost")}
      </div>
    </div>
  </div>
</div>
""",
        "js": "invoice",
    },
    # ---------------------------------------------------------------- 2
    {
        "slug": "freelance-rate-calculator",
        "name": "Freelance Rate Calculator",
        "tagline": "Turn the salary you want into the hourly rate you must actually charge.",
        "category": "freelance",
        "description": (
            "Most freelancers pick a rate by guessing. This calculator does it properly: it starts "
            "from the income you want, adds your costs, taxes and target profit, then divides by "
            "the hours you can realistically bill — so you see the true hourly rate behind every "
            "invoice."
        ),
        "how_to": [
            "Enter the annual take-home income you want to earn from freelancing.",
            "Add your yearly business costs — software, insurance, accountant, equipment.",
            "Set your tax and profit percentages, and how many hours a week you can actually bill.",
            "Read the required day rate and hourly rate, then compare them against your current rate.",
        ],
        "explain": (
            "<p>The calculator works backwards from the income you want:</p>"
            "<ul><li><code>required revenue = (target income + annual costs) ÷ (1 − tax %) ÷ (1 − profit %)</code></li>"
            "<li><code>billable hours per year = billable hours per week × working weeks</code></li>"
            "<li><code>hourly rate = required revenue ÷ billable hours per year</code></li>"
            "<li><code>effective rate = required revenue ÷ total working hours</code> — the number "
            "that reflects admin, sales and downtime.</li></ul>"
            "<p>The effective rate is the honest one. A freelancer who bills 20 hours a week but "
            "works 45 will need a <em>higher</em> hourly rate than one who bills 30.</p>"
        ),
        "when": (
            "<p>Run this before every rate review: annually, when costs rise, or when you move from "
            "part-time to full-time. Quote the <em>effective rate</em> as your floor — anything below "
            "it means the work pays less than the job you gave up.</p>"
        ),
        "faq": [
            (
                "Why is my rate higher than I expected?",
                "Because a rate based only on billable hours ignores the admin, invoicing, sales and "
                "learning time that never appears on an invoice. The effective rate makes that "
                "visible.",
            ),
            (
                "How many billable hours should I assume?",
                "Most full-time freelancers bill 20–30 hours a week out of 40–45 working hours. "
                "Replacing a salary usually needs 25–30 billable hours, not 40.",
            ),
            (
                "Should I invoice hourly or fixed price?",
                "Use the hourly figure to set your floor, then quote fixed price when the scope is "
                "clear. Our comparison covers the trade-off in detail.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="freelance-rate-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="rate-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">What you want to earn</h3>
        {f("Target annual take-home income", "rate-target", "number", "60000", 'min="0" step="100"')}
        {f("Annual business costs", "rate-costs", "number", "6000", 'min="0" step="100"')}
        {f("Tax + social security (%)", "rate-tax", "number", "30", 'min="0" max="80" step="0.5"')}
        {f("Target profit margin (%)", "rate-margin", "number", "20", 'min="0" max="80" step="1"')}
      </div>
      <div class="form-section">
        <h3 class="form-h">Your capacity</h3>
        {f("Working weeks per year", "rate-weeks", "number", "46", 'min="1" max="52" step="1"')}
        {f("Billable hours per week", "rate-billable", "number", "25", 'min="1" max="80" step="0.5"')}
        {f("Non-billable hours per week", "rate-admin", "number", "15", 'min="0" max="60" step="0.5"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid" id="rate-results">
        <div class="result primary"><span class="result-label">Required hourly rate</span><b id="rate-hourly">—</b><small>before tax</small></div>
        <div class="result"><span class="result-label">Effective hourly rate</span><b id="rate-effective">—</b><small>after admin &amp; downtime</small></div>
        <div class="result"><span class="result-label">Required day rate (8h)</span><b id="rate-day">—</b><small>what to put on proposals</small></div>
        <div class="result"><span class="result-label">Required revenue per year</span><b id="rate-revenue">—</b><small>invoices you must send</small></div>
      </div>
      <table class="calc-table" id="rate-breakdown">
        <tbody>
          <tr><td>Target take-home</td><td id="rate-b-target">—</td></tr>
          <tr><td>Business costs added</td><td id="rate-b-costs">—</td></tr>
          <tr><td>Tax loaded on top</td><td id="rate-b-tax">—</td></tr>
          <tr><td>Profit margin reserved</td><td id="rate-b-margin">—</td></tr>
          <tr class="strong"><td>Annual revenue required</td><td id="rate-b-rev">—</td></tr>
          <tr><td>Billable hours per year</td><td id="rate-b-hours">—</td></tr>
          <tr><td>Total working hours per year</td><td id="rate-b-total">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Tip: if your effective rate is below the local median professional "
      "salary, your scope is too tight or your rate is too low — adjust the inputs above to see "
      "what changes.</p>
    </div>
  </div>
</div>
""",
        "js": "rate",
    },
    # ---------------------------------------------------------------- 3
    {
        "slug": "profit-margin-calculator",
        "name": "Profit Margin Calculator",
        "tagline": "See margin and markup side by side, and what each one really means.",
        "category": "finance",
        "description": (
            "Margin and markup are not the same number, and mixing them up quietly costs money. "
            "This calculator shows gross margin, net margin, markup percentage and the exact "
            "price you need to charge to hit a target margin."
        ),
        "how_to": [
            "Choose whether you know your revenue or your costs.",
            "Enter revenue, cost of goods sold and any other operating costs.",
            "Read the margin, markup and net profit figures side by side.",
            "Use the target-margin field to work backwards to the price you should charge.",
        ],
        "explain": (
            "<ul>"
            "<li><code>gross profit = revenue − cost of goods sold</code></li>"
            "<li><code>gross margin % = gross profit ÷ revenue × 100</code></li>"
            "<li><code>markup % = gross profit ÷ cost of goods sold × 100</code></li>"
            "<li><code>net profit = gross profit − operating costs</code></li>"
            "<li><code>price needed for target margin = costs ÷ (1 − target margin)</code></li>"
            "</ul>"
            "<p>A 50% markup is a 33.3% margin. That gap is why a quote built on markup usually "
            "lands under the margin you promised yourself.</p>"
        ),
        "when": (
            "<p>Use it when a client asks for a discount, when you set retail or wholesale prices, "
            "and whenever you review which products or services actually carry the business. "
            "Products with 70%+ gross margin are the ones worth pushing.</p>"
        ),
        "faq": [
            (
                "What is the difference between margin and markup?",
                "Margin is a percentage of the selling price; markup is a percentage of the cost. "
                "Margin is what appears on the income statement and in valuation maths.",
            ),
            (
                "What is a good gross margin?",
                "Software and digital services commonly run 70–90%. Retail e-commerce is often "
                "30–50%. Agency work usually lands between 40–70%.",
            ),
            (
                "How do I calculate a 40% margin on a cost of $500?",
                "Divide $500 by (1 − 0.40) = $833.33. That is the price you must charge to keep 40% "
                "of it as profit.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="profit-margin-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="margin-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Mode</h3>
        {sf("I know my…", "margin-mode", [("Revenue (and costs)", "revenue"),
                                          ("Costs (and target margin)", "cost")])}
      </div>
      <div class="form-section" id="margin-revenue-box">
        <h3 class="form-h">Numbers</h3>
        {f("Revenue / sales", "margin-revenue", "number", "10000", 'min="0" step="100"')}
        {f("Cost of goods sold", "margin-cogs", "number", "6000", 'min="0" step="100"')}
        {f("Other operating costs", "margin-opex", "number", "1500", 'min="0" step="100"')}
      </div>
      <div class="form-section" id="margin-cost-box" hidden>
        <h3 class="form-h">Numbers</h3>
        {f("Total cost", "margin-cost", "number", "6000", 'min="0" step="100"')}
        {f("Target margin (%)", "margin-target", "number", "40", 'min="1" max="99" step="0.5"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Gross margin</span><b id="m-margin">—</b><small>of revenue</small></div>
        <div class="result"><span class="result-label">Markup</span><b id="m-markup">—</b><small>of cost</small></div>
        <div class="result"><span class="result-label">Net profit</span><b id="m-net">—</b><small>after operating costs</small></div>
        <div class="result"><span class="result-label">Net margin</span><b id="m-netmargin">—</b><small>of revenue</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Revenue</td><td id="m-b-rev">—</td></tr>
          <tr><td>Cost of goods sold</td><td id="m-b-cogs">—</td></tr>
          <tr><td>Gross profit</td><td id="m-b-gp">—</td></tr>
          <tr><td>Other operating costs</td><td id="m-b-opex">—</td></tr>
          <tr class="strong"><td>Net profit</td><td id="m-b-net">—</td></tr>
          <tr><td>Price needed for target margin</td><td id="m-b-target">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint" id="m-tip">Switching to cost mode shows the price you need to charge for
      a specific margin — the number most people get wrong.</p>
    </div>
  </div>
</div>
""",
        "js": "margin",
    },
    # ---------------------------------------------------------------- 4
    {
        "slug": "break-even-calculator",
        "name": "Break-Even Calculator",
        "tagline": "How many sales or billable hours cover your fixed costs?",
        "category": "finance",
        "description": (
            "Find the point where revenue exactly covers your costs — in units sold, in monthly "
            "billable hours, or in revenue. Useful for pricing a retainer, deciding whether a "
            "project is worth taking, and setting a sales target for the year."
        ),
        "how_to": [
            "Enter your fixed costs per month — rent, subscriptions, insurance, salary.",
            "Enter your price per unit and the variable cost of delivering it.",
            "For a services version, set the hourly rate and your monthly expenses instead.",
            "Read the break-even volume and how much headroom you have against your current sales.",
        ],
        "explain": (
            "<p>Unit break-even:</p>"
            "<p><code>break-even units = fixed costs ÷ (price − variable cost per unit)</code></p>"
            "<p>The gap between price and variable cost is the <em>contribution margin</em>. The "
            "break-even point is where total contribution equals fixed costs. Below it you lose "
            "money on every additional sale.</p>"
            "<p>For services, replace units with hours: "
            "<code>break-even hours = monthly fixed costs ÷ hourly rate</code>.</p>"
        ),
        "when": (
            "<p>Run it before signing a lease, before taking on a long-term retainer, and when you "
            "set an annual revenue goal. If your break-even point is higher than your realistic "
            "monthly volume, the plan does not work.</p>"
        ),
        "faq": [
            (
                "What counts as a fixed cost?",
                "Costs that stay the same whether you sell one unit or a thousand: rent, salaries, "
                "software subscriptions, insurance, accounting fees.",
            ),
            (
                "How do I find my contribution margin?",
                "Subtract the variable cost of one unit from its selling price. On a $100 product "
                "that costs $40 to deliver, the contribution margin is $60.",
            ),
            (
                "How much headroom should a new business have?",
                "Aim to break even within the first three months and to be at 1.5× break-even by the "
                "end of year one — that leaves room for a slow month.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="break-even-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="be-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Mode</h3>
        {sf("Business type", "be-mode", [("Products (units sold)", "units"),
                                         ("Services (billable hours)", "hours")])}
      </div>
      <div class="form-section">
        <h3 class="form-h">Costs</h3>
        {f("Fixed costs per month", "be-fixed", "number", "4000", 'min="0" step="50"')}
      </div>
      <div class="form-section" id="be-units-box">
        <h3 class="form-h">Per unit</h3>
        {f("Selling price", "be-price", "number", "99", 'min="0" step="1"')}
        {f("Variable cost per unit", "be-variable", "number", "39", 'min="0" step="1"')}
        {f("Units sold per month", "be-units", "number", "60", 'min="0" step="1"')}
      </div>
      <div class="form-section" id="be-hours-box" hidden>
        <h3 class="form-h">Per hour</h3>
        {f("Hourly rate", "be-rate", "number", "80", 'min="0" step="1"')}
        {f("Billable hours per month", "be-hours", "number", "100", 'min="0" step="1"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Break-even volume</span><b id="be-point">—</b><small id="be-point-unit">units / month</small></div>
        <div class="result"><span class="result-label">Break-even revenue</span><b id="be-revenue">—</b><small>per month</small></div>
        <div class="result"><span class="result-label">Contribution per unit</span><b id="be-contrib">—</b><small>price − variable cost</small></div>
        <div class="result"><span class="result-label">Headroom</span><b id="be-headroom">—</b><small>vs your current volume</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Contribution margin ratio</td><td id="be-b-ratio">—</td></tr>
          <tr><td>Revenue at current volume</td><td id="be-b-rev">—</td></tr>
          <tr><td>Profit at current volume</td><td id="be-b-profit">—</td></tr>
          <tr class="strong"><td>Break-even revenue</td><td id="be-b-berev">—</td></tr>
          <tr><td>Margin of safety</td><td id="be-b-safety">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Margin of safety is the percentage drop in sales you could survive
      before losing money — most healthy small businesses want 25% or more.</p>
    </div>
  </div>
</div>
""",
        "js": "breakeven",
    },
    # ---------------------------------------------------------------- 5
    {
        "slug": "job-offer-comparison",
        "name": "Job Offer Comparison Calculator",
        "tagline": "Compare two offers on total compensation, not just the headline salary.",
        "category": "career",
        "description": (
            "Two offers with the same base salary are rarely worth the same. This calculator "
            "normalises salary, bonus, equity, pension or 401(k) match, commuting cost and "
            "location cost of living so you can see which offer is genuinely better."
        ),
        "how_to": [
            "Enter the base salary for each offer.",
            "Add bonus percentage, equity value and any employer retirement or pension match.",
            "Add commute or relocation costs and the cost-of-living index for each location.",
            "Compare total compensation, monthly net and the percentage difference.",
        ],
        "explain": (
            "<p>The calculator builds a comparable annual figure for each offer:</p>"
            "<p><code>total comp = salary × (1 + bonus %) + equity + employer match − commute cost</code><br>"
            "<code>adjusted comp = total comp ÷ (cost-of-living index ÷ 100)</code></p>"
            "<p>Cost of living is applied as a divisor so a $100,000 role in a city with an index "
            "of 130 is compared fairly with a $80,000 role in a city with an index of 100. Monthly "
            "net is estimated with the tax rate you enter and is an approximation, not tax advice.</p>"
        ),
        "when": (
            "<p>Use it whenever you have two live offers, or when a counter-offer arrives. Compare "
            "offers in the same currency, on the same start date, and with the same role scope — "
            "otherwise the numbers will mislead you.</p>"
        ),
        "faq": [
            (
                "How should I value equity?",
                "Use the value you could realistically realise — the vesting schedule and the current "
                "share price matter more than the headline grant. If you cannot sell it within three "
                "years, discount it heavily.",
            ),
            (
                "Is the cost-of-living adjustment fair?",
                "It is a rough normalisation, not an exact purchasing-power calculation. It is still "
                "far better than comparing two raw salaries from different cities.",
            ),
            (
                "Should I count my commute as a cost?",
                "Yes — price it as time plus money: hours per week × 52 × your hourly rate, plus fuel "
                "or season tickets. Many people underestimate it by half.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="job-offer-comparison">
  <div class="tool-grid">
    <form class="tool-form" id="offer-form" autocomplete="off">
      <div class="form-section form-section--row">
        <h3 class="form-h">Offer A</h3>
        <h3 class="form-h">Offer B</h3>
      </div>
      <div class="form-section form-section--row">
        <div>
          {f("Base salary", "a-salary", "number", "90000", 'min="0" step="1000"')}
          {f("Bonus (%)", "a-bonus", "number", "10", 'min="0" step="1"')}
          {f("Equity value / year", "a-equity", "number", "0", 'min="0" step="500"')}
        </div>
        <div>
          {f("Base salary", "b-salary", "number", "95000", 'min="0" step="1000"')}
          {f("Bonus (%)", "b-bonus", "number", "5", 'min="0" step="1"')}
          {f("Equity value / year", "b-equity", "number", "0", 'min="0" step="500"')}
        </div>
      </div>
      <div class="form-section form-section--row">
        <div>
          {f("Employer pension / 401(k) match", "a-match", "number", "0", 'min="0" step="100"')}
          {f("Commute cost / year", "a-commute", "number", "3000", 'min="0" step="100"')}
          {f("Cost of living index", "a-col", "number", "100", 'min="40" max="250" step="1"')}
        </div>
        <div>
          {f("Employer pension / 401(k) match", "b-match", "number", "0", 'min="0" step="100"')}
          {f("Commute cost / year", "b-commute", "number", "0", 'min="0" step="100"')}
          {f("Cost of living index", "b-col", "number", "100", 'min="40" max="250" step="1"')}
        </div>
      </div>
      <div class="form-section form-section--row">
        {f("Estimated tax rate (%)", "offer-tax", "number", "30", 'min="0" max="60" step="1"')}
        {f("Your own hourly rate (for commute time)", "offer-hourly", "number", "50", 'min="0" step="5"')}
        {f("Commute hours / week", "offer-commute-h", "number", "0", 'min="0" step="1"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result"><span class="result-label">Offer A — total comp</span><b id="o-a-total">—</b><small id="o-a-adj">—</small></div>
        <div class="result"><span class="result-label">Offer B — total comp</span><b id="o-b-total">—</b><small id="o-b-adj">—</small></div>
        <div class="result primary"><span class="result-label">Better offer</span><b id="o-winner">—</b><small id="o-difference">—</small></div>
        <div class="result"><span class="result-label">Monthly net (est.)</span><b id="o-net">—</b><small>after your tax rate</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>A — salary + bonus</td><td id="o-a-cash">—</td></tr>
          <tr><td>A — adjusted for cost of living</td><td id="o-a-adjrow">—</td></tr>
          <tr><td>B — salary + bonus</td><td id="o-b-cash">—</td></tr>
          <tr><td>B — adjusted for cost of living</td><td id="o-b-adjrow">—</td></tr>
          <tr class="strong"><td>Difference in adjusted comp</td><td id="o-diff-row">—</td></tr>
          <tr><td>Commute time cost / year</td><td id="o-commute">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Set both cost-of-living indexes to 100 if you are comparing offers in the
      same city. The commute time cost uses your freelance rate as the value of an hour.</p>
    </div>
  </div>
</div>
""",
        "js": "offer",
    },
    # ---------------------------------------------------------------- 6
    {
        "slug": "sla-uptime-calculator",
        "name": "SLA Uptime & Error Budget Calculator",
        "tagline": "Turn an uptime target into minutes of downtime and a request error budget.",
        "category": "devops",
        "description": (
            "An SLA of 99.9% sounds impressive until you see it means eight minutes of downtime a "
            "week. This calculator converts any uptime target into allowed downtime, works out the "
            "error budget for a given number of requests, and shows how quickly a burn rate "
            "exhausts it."
        ),
        "how_to": [
            "Enter the uptime percentage your SLA promises.",
            "Choose the period the SLA is measured over — day, week, month or year.",
            "Enter monthly request volume to get the request error budget.",
            "Check the burn rate figures to see how many incidents the allowance covers.",
        ],
        "explain": (
            "<p>Allowed downtime is the complement of the target:</p>"
            "<p><code>allowed downtime = period length × (1 − uptime target)</code></p>"
            "<p>For request-based budgets:</p>"
            "<p><code>allowed failures = requests × (1 − uptime target)</code></p>"
            "<p>A burn rate of 1.0 spends the budget exactly over the period. A burn rate of 10 "
            "means the current incident is ten times worse than sustainable — at that rate the "
            "monthly budget is gone in a fraction of the period. Teams usually alert at a burn "
            "rate around 2 and page at 10.</p>"
        ),
        "when": (
            "<p>Use it when writing or reviewing an SLA, when negotiating a credit schedule with a "
            "customer, and when deciding whether an incident can be absorbed inside the error "
            "budget. It also settles arguments about what \"three nines\" really costs.</p>"
        ),
        "faq": [
            (
                "What is the difference between uptime and availability?",
                "Uptime is the share of time a service is up. Availability adds the constraint that "
                "requests must also succeed within a response time. SLAs often measure both.",
            ),
            (
                "How many nines do I actually need?",
                "99% (one nine) is an internal tool. 99.9% is typical for a paid SaaS product. "
                "99.95% and above usually cost more than the revenue they protect.",
            ),
            (
                "What happens when the error budget is exhausted?",
                "Most well-run teams freeze feature releases and focus entirely on reliability until "
                "the budget recovers. That is the point of having one — it makes the trade-off "
                "explicit rather than political.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="sla-uptime-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="sla-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Target</h3>
        {f("Uptime target (%)", "sla-target", "number", "99.9", 'min="50" max="100" step="0.001"')}
        {sf("Measured over", "sla-period", [("1 day", "day"), ("1 week", "week"),
                                            ("1 month (30 days)", "month"), ("1 year (365 days)", "year")])}
        {f("Requests per month", "sla-requests", "number", "1000000", 'min="0" step="10000"')}
        {f("Current incident impact (%)", "sla-burn", "number", "10", 'min="1" step="0.5"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Allowed downtime</span><b id="sla-down">—</b><small id="sla-down-unit">per period</small></div>
        <div class="result"><span class="result-label">Allowed failures / month</span><b id="sla-fails">—</b><small>requests you may lose</small></div>
        <div class="result"><span class="result-label">Minutes per incident</span><b id="sla-incident">—</b><small>if split into 4 incidents</small></div>
        <div class="result"><span class="result-label">Budget burn rate</span><b id="sla-burnout">—</b><small>how fast it is spent</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Downtime as % of period</td><td id="sla-b-pct">—</td></tr>
          <tr><td>Allowed downtime, seconds</td><td id="sla-b-sec">—</td></tr>
          <tr><td>Allowed downtime, hours</td><td id="sla-b-hours">—</td></tr>
          <tr><td>Allowed downtime, days (yearly view)</td><td id="sla-b-days">—</td></tr>
          <tr class="strong"><td>Error budget consumed</td><td id="sla-b-consumed">—</td></tr>
          <tr><td>Time to exhaust budget at this burn rate</td><td id="sla-b-exhaust">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Reference points: 99% = 3.65 days/year · 99.9% = 8.76 hours/year ·
      99.95% = 4.38 hours/year · 99.99% = 52.6 minutes/year.</p>
    </div>
  </div>
</div>
""",
        "js": "sla",
    },
    # ---------------------------------------------------------------- 7
    {
        "slug": "meeting-cost-calculator",
        "name": "Meeting Cost Calculator",
        "tagline": "What a meeting really costs in salary time — per meeting, per week, per year.",
        "category": "productivity",
        "description": (
            "Calculate the true cost of meetings and recurring meetings, including the cost of "
            "the hour before and after that nobody ever manages. Use it to prioritise which "
            "meetings to shorten, cancel or shorten to a message."
        ),
        "how_to": [
            "Enter the number of people who attend, including you.",
            "Set the average loaded hourly cost of an attendee — salary plus overhead.",
            "Add the meeting length and how often it repeats.",
            "Read the cost per meeting, per week and per year.",
        ],
        "explain": (
            "<p><code>cost per meeting = attendees × hourly cost × (minutes ÷ 60)</code></p>"
            "<p>The same formula multiplied by meetings per week and weeks per year gives the "
            "annual figure. Many teams add a \"pre-meeting tax\" — the 10 minutes before and after "
            "the slot that get eaten by context switching. Including it typically adds 25–50% to "
            "the headline number.</p>"
        ),
        "when": (
            "<p>Run it on the meetings you personally attend, then on your team's recurring "
            "calendar. The result is usually uncomfortable, and it is the most persuasive argument "
            "you will ever have for cutting a meeting that does not need to exist.</p>"
        ),
        "faq": [
            (
                "What is a loaded hourly cost?",
                "Annual salary divided by 1,800 working hours, plus employer overhead such as "
                "benefits, equipment and office cost. For most teams this is 1.3–1.6× the salary.",
            ),
            (
                "How do I justify cutting a meeting?",
                "Lead with the cost, then offer the cheaper alternative — a written update, a "
                "recorded demo or a decision document with a deadline. Most managers accept it "
                "quickly when the numbers are on screen.",
            ),
            (
                "What is the hidden cost of back-to-back meetings?",
                "Context switching. Research on task switching suggests it can cost several minutes "
                "of focus per switch, which is why back-to-back hour-long meetings are often "
                "slower than four shorter meetings with gaps.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="meeting-cost-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="meet-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">The meeting</h3>
        {f("Attendees (including you)", "mt-people", "number", "8", 'min="1" max="500" step="1"')}
        {f("Average loaded hourly cost", "mt-rate", "number", "65", 'min="0" step="1"')}
        {f("Minutes long", "mt-minutes", "number", "60", 'min="5" max="480" step="5"')}
        {f("Meetings per week", "mt-weekly", "number", "1", 'min="0" max="100" step="0.5"')}
        {f("Weeks per year", "mt-weeks", "number", "46", 'min="1" max="52" step="1"')}
        {f("Pre/post meeting minutes per person", "mt-tax", "number", "5", 'min="0" max="60" step="1"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Cost per meeting</span><b id="mt-one">—</b><small>including prep and recovery time</small></div>
        <div class="result"><span class="result-label">Cost per week</span><b id="mt-week">—</b><small>for this meeting alone</small></div>
        <div class="result"><span class="result-label">Cost per year</span><b id="mt-year">—</b><small>this meeting alone</small></div>
        <div class="result"><span class="result-label">Cost per attendee</span><b id="mt-person">—</b><small>per meeting</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Meeting hours incl. overhead</td><td id="mt-b-hours">—</td></tr>
          <tr><td>Combined hourly cost of attendees</td><td id="mt-b-rate">—</td></tr>
          <tr class="strong"><td>Cost per meeting</td><td id="mt-b-one">—</td></tr>
          <tr><td>Equivalent days of work (1 person)</td><td id="mt-b-days">—</td></tr>
          <tr><td>Savings if shortened by 15 min</td><td id="mt-b-save">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Tip: ten people in a one-hour meeting with a $65 loaded rate costs about
      $650 — more than most tools this site sells.</p>
    </div>
  </div>
</div>
""",
        "js": "meeting",
    },
    # ---------------------------------------------------------------- 8
    {
        "slug": "percentage-calculator",
        "name": "Percentage Calculator",
        "tagline": "Percent of, percent change, discount and percentage increase in one place.",
        "category": "quickmath",
        "description": (
            "Four percentage calculations in one page: what is X percent of Y, what percent is X of "
            "Y, the percent change between two values, and a price after a discount or with a "
            "percentage increase. All results update as you type."
        ),
        "how_to": [
            "Choose the calculation you need at the top of the tool.",
            "Enter the two values — the calculator handles the rest.",
            "Read the result and the working shown underneath.",
            "Copy the result if you need it in an email or spreadsheet.",
        ],
        "explain": (
            "<p><code>X percent of Y = (Y ÷ 100) × X</code></p>"
            "<p><code>percent change = (new − old) ÷ old × 100</code> — negative means a decrease.</p>"
            "<p><code>price after discount = price × (1 − discount ÷ 100)</code></p>"
            "<p><code>price after increase = price × (1 + increase ÷ 100)</code></p>"
            "<p>To move <em>up</em> by a percentage, multiply. To move <em>down</em>, divide: a "
            "20% drop from $100 is $100 ÷ 1.2 = $83.33, not $80.</p>"
        ),
        "when": (
            "<p>Everyday pricing, salary negotiations, invoice discounts, year-on-year growth "
            "reporting and spreadsheet debugging. If a spreadsheet returns a number you do not "
            "trust, this is the fastest way to check it.</p>"
        ),
        "faq": [
            (
                "How do I calculate a 15% tip?",
                "Find 15% of the bill and add it to the bill. On $80 that is $12 of tip, so $92 in "
                "total. Our calculator does both steps at once.",
            ),
            (
                "Why is a 20% decrease not the same as taking off 20%?",
                "Because 20% of $100 is $20, but 20% of $80 is $16. A round trip of down 20% and "
                "up 20% does not return you to the start.",
            ),
            (
                "How do I express one number as a percentage of another?",
                "Divide the part by the whole and multiply by 100. A $120 tip on a $400 bill is "
                "30%.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="percentage-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="pct-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Calculation</h3>
        <div class="tabs" id="pct-tabs">
          <button type="button" class="tab is-active" data-mode="of">X % of Y</button>
          <button type="button" class="tab" data-mode="is">X is what % of Y</button>
          <button type="button" class="tab" data-mode="change">% change</button>
          <button type="button" class="tab" data-mode="disc">Discount</button>
          <button type="button" class="tab" data-mode="inc">Increase</button>
        </div>
      </div>
      <div class="form-section">
        <div id="pct-a-row"><h3 class="form-h">Value A</h3>{f("Value A", "pct-a", "number", "15", 'step="any"')}</div>
        <div id="pct-b-row"><h3 class="form-h">Value B</h3>{f("Value B", "pct-b", "number", "200", 'step="any"')}</div>
        <p class="tool-hint" id="pct-explain">Calculates the percentage of one value.</p>
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Result</span><b id="pct-result">—</b><small id="pct-result-label">percentage</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Working</td><td id="pct-work">—</td></tr>
          <tr><td>Decimal form</td><td id="pct-dec">—</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
""",
        "js": "percent",
    },
    # ---------------------------------------------------------------- 9
    {
        "slug": "timezone-meeting-planner",
        "name": "Time Zone Meeting Planner",
        "tagline": "Find a slot that works for everyone, with working hours respected.",
        "category": "quickmath",
        "description": (
            "Add your own time zone and the other participants' zones, set everyone's working hours, "
            "and the planner highlights every hour that is mutually available. Also shows each "
            "participant's local time for the slot you pick."
        ),
        "how_to": [
            "Set your home time zone and choose a date.",
            "Add the other participants and their time zones.",
            "Adjust each person's working hours if they are not standard.",
            "Pick a slot from the overlap table — the local times for everyone are shown live.",
        ],
        "explain": (
            "<p>Every date and time is converted to UTC behind the scenes using the IANA time zone "
            "database, so daylight saving changes are handled automatically. For each hour of the "
            "day, the planner checks whether it falls inside every participant's working window in "
            "their own local time. Hours where all of them overlap are marked as good; hours that "
            "work for most but not all are marked as partial.</p>"
        ),
        "when": (
            "<p>Any distributed team meeting: recurring stand-ups, client calls across regions, "
            "handoffs between support and engineering. Pick the earliest good slot and rotate the "
            "unfair time slots rather than always making the same person take the early call.</p>"
        ),
        "faq": [
            (
                "How many time zones can I add?",
                "As many as you need — add a row per participant. The overlap table is recalculated "
                "instantly as you add people.",
            ),
            (
                "Does this handle daylight saving?",
                "Yes. The planner uses the full IANA time zone database, so the offset for each zone "
                "changes on the correct date each year.",
            ),
            (
                "What if no hour works for everyone?",
                "Aim for partial overlap and rotate the inconvenient slot, or split the meeting into "
                "an asynchronous written update plus one short live session for decisions.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="timezone-meeting-planner">
  <div class="tool-grid">
    <form class="tool-form" id="tz-form" autocomplete="off">
      <div class="form-section form-section--row">
        {f("Date", "tz-date", "date")}
        {sf("Your time zone", "tz-zone", [
            ("UTC", "UTC"), ("Europe/London", "Europe/London"), ("Europe/Berlin", "Europe/Berlin"),
            ("Europe/Madrid", "Europe/Madrid"), ("Asia/Shanghai", "Asia/Shanghai"),
            ("Asia/Tokyo", "Asia/Tokyo"), ("Asia/Singapore", "Asia/Singapore"),
            ("Asia/Kolkata", "Asia/Kolkata"), ("Australia/Sydney", "Australia/Sydney"),
            ("America/New_York", "America/New_York"), ("America/Chicago", "America/Chicago"),
            ("America/Denver", "America/Denver"), ("America/Los_Angeles", "America/Los_Angeles"),
            ("America/Sao_Paulo", "America/Sao_Paulo"), ("Africa/Johannesburg", "Africa/Johannesburg"),
        ])}
      </div>
      <div class="form-section">
        <h3 class="form-h">Participants</h3>
        <div id="tz-people"></div>
        <button type="button" class="btn btn--small" id="tz-add">+ Add participant</button>
      </div>
    </form>
    <div class="tool-out">
      <div class="tz-summary" id="tz-summary"></div>
      <div class="tz-table-wrap">
        <table class="tz-table" id="tz-table">
          <thead id="tz-thead"></thead>
          <tbody id="tz-tbody"></tbody>
        </table>
      </div>
      <p class="tool-hint">Rows marked <b>good</b> work for everyone; <b>partial</b> works for most
      people; <b>bad</b> is outside normal working hours for someone.</p>
    </div>
  </div>
</div>
""",
        "js": "tz",
    },
    # ---------------------------------------------------------------- 10
    {
        "slug": "unit-converter",
        "name": "Metric & Imperial Unit Converter",
        "tagline": "Length, weight, temperature, volume, speed, data and time in one converter.",
        "category": "quickmath",
        "description": (
            "A fast general-purpose converter covering the units that come up in product specs, "
            "shipping, cooking and engineering paperwork: millimetres to inches, kilograms to "
            "pounds, Celsius to Fahrenheit, litres to gallons, Mbps to MB/s and more."
        ),
        "how_to": [
            "Pick the unit category — length, weight, temperature, volume, speed, data or time.",
            "Choose the unit you are converting from and the unit you want.",
            "Type a value; the result updates as you type.",
            "Use the swap button to reverse the calculation.",
        ],
        "explain": (
            "<p>Conversions use fixed factors for most categories — 1 inch = 25.4 mm exactly, "
            "1 pound = 0.45359237 kg exactly. Temperature is the exception because it is an affine "
            "conversion:</p>"
            "<p><code>°F = (°C × 9 ÷ 5) + 32</code><br>"
            "<code>°C = (°F − 32) × 5 ÷ 9</code></p>"
            "<p>Everything else is a straight multiply-and-divide against the base unit of the "
            "category (metres, kilograms, litres, metres per second, bytes, seconds).</p>"
        ),
        "when": (
            "<p>Reading supplier specifications, filling in a customs form, working out whether a "
            "server spec or a shipping quote makes sense, or converting a recipe from US to metric "
            "measurements.</p>"
        ),
        "faq": [
            (
                "How many inches is 30 cm?",
                "30 cm is 11.81 inches (1 inch = 2.54 cm exactly).",
            ),
            (
                "Is the conversion for temperature linear?",
                "No — that is why it needs an offset. Freezing points differ: 32 °F = 0 °C, and "
                "212 °F = 100 °C.",
            ),
            (
                "What about Mbps versus MB/s?",
                "They are not the same unit. Mbps is megabits per second; MB/s is megabytes per "
                "second. 1 MB/s = 8 Mbps.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="unit-converter">
  <div class="tool-grid">
    <form class="tool-form" id="unit-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Category</h3>
        {sf("Type", "unit-cat", [("Length", "length"), ("Weight / mass", "weight"),
                                 ("Temperature", "temp"), ("Volume", "volume"),
                                 ("Speed", "speed"), ("Data storage", "data"), ("Time", "time")])}
        {f("Value", "unit-value", "number", "1", 'step="any"')}
        {sf("From", "unit-from", [("Metre", "m")])}
        {sf("To", "unit-to", [("Foot", "ft")])}
        <button type="button" class="btn btn--small" id="unit-swap">⇄ Swap units</button>
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid">
        <div class="result primary"><span class="result-label">Result</span><b id="unit-result">—</b><small id="unit-result-label">—</small></div>
      </div>
      <table class="calc-table">
        <tbody>
          <tr><td>Value</td><td id="unit-b-value">—</td></tr>
          <tr><td>Equals</td><td id="unit-b-eq">—</td></tr>
          <tr><td>Common equivalent</td><td id="unit-b-alt">—</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
""",
        "js": "unit",
    },
]
