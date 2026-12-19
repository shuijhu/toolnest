"""ToolNest 工具定义（第二批）：2026-12 新增的 6 个工具。

与 tools.py 分开存放，避免单文件过大。build.py 里合并为 TOOLS = BASE + EXTRA。
选题依据：AdSense 单价最高的几类词 —— 薪资/税务/金融计算器（payroll / VAT / overtime /
loan）与高流量的开发、文本类工具（JSON / word counter）。
"""

from __future__ import annotations

from tools import area, btn, f, sf

TOOLS: list[dict] = [
    # ================================================================ 1 payroll
    {
        "slug": "payroll-calculator",
        "name": "Payroll Calculator",
        "tagline": "Turn a gross salary into real take-home pay, with tax, social security and employer cost.",
        "category": "career",
        "description": (
            "Calculate your net pay from a gross salary. Enter the gross amount, the income tax "
            "rate, social security percentage and any other deductions, and see exactly what "
            "lands in your bank account each month — plus what your employer actually pays once "
            "employer contributions are added. Runs entirely in your browser."
        ),
        "how_to": [
            "Enter your gross pay — annual salary, monthly salary, weekly wage or hourly rate.",
            "Pick how often you are paid from the pay-frequency list.",
            "Add your income tax rate and social security percentage as bracket rates.",
            "Add any fixed monthly deductions such as a pension or a student-loan repayment.",
            "Read the net figure, then use the effective rate when comparing two job offers.",
        ],
        "explain": (
            "<p>The calculation runs from gross to net in the same order a payroll system does:</p>"
            "<p><code>gross per period = gross amount ÷ payments per year</code><br>"
            "<code>income tax = gross per period × tax rate</code><br>"
            "<code>social security = gross per period × social security rate</code><br>"
            "<code>net pay = gross per period − tax − social security − other deductions</code></p>"
            "<p>Employer cost is calculated separately: "
            "<code>employer cost = gross + gross × employer contribution rate</code>. That figure "
            "is what a company spends to employ you, which is why it is often higher than the "
            "salary written in the offer letter.</p>"
            "<p>Bracket rates are an estimate. If you want an exact number, run your numbers "
            "through your country's official withholding calculator or your payroll provider's "
            "estimator — then use this tool as a cross-check.</p>"
        ),
        "when": (
            "<p>Use it when comparing a job offer against your current salary, when you are "
            "negotiating a sign-on bonus or relocation package, or when you want to know what "
            "hourly rate your salary really represents. To turn that rate into a freelance "
            "equivalent, plug the net pay into the "
            "<a href=\"/tools/freelance-rate-calculator/\">freelance rate calculator</a>, which "
            "also accounts for unpaid time and business costs.</p>"
        ),
        "faq": [
            (
                "Is the take-home figure exact?",
                "It is an estimate based on flat percentage rates. Real payroll uses tax brackets, "
                "allowances and per-region social security caps, so the real figure can differ by "
                "a few percent. Treat the result as a planning number, not a payslip.",
            ),
            (
                "Why is employer cost higher than my salary?",
                "Most employers also pay social security, pension and sometimes health or bonus "
                "on top of the gross salary. A €60,000 salary with a 15% employer contribution "
                "costs the company about €69,000.",
            ),
            (
                "How do I compare two job offers with different structures?",
                "Convert both to the same basis first — net take-home per year for yourself, and "
                "employer cost per year for the company. Then add the value of benefits, "
                "commuting time and flexibility on top of both numbers.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="payroll-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="pay-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Gross pay</h3>
        {sf("Pay frequency", "pay-frequency", [("Per year", "1"), ("Per month", "12"),
                                               ("Per week", "52"), ("Per day", "260"),
                                               ("Per hour", "2080")], "1")}
        {f("Gross amount per period", "pay-amount", "number", "60000", 'min="0" step="100"')}
      </div>
      <div class="form-section">
        <h3 class="form-h">Deductions</h3>
        {f("Income tax rate (%)", "pay-tax", "number", "20", 'min="0" max="80" step="0.5"')}
        {f("Social security (%)", "pay-ss", "number", "7.5", 'min="0" max="50" step="0.1"')}
        {f("Other deductions per period", "pay-other", "number", "0", 'min="0" step="10"')}
      </div>
      <div class="form-section">
        <h3 class="form-h">Employer side</h3>
        {f("Employer contributions (%)", "pay-employer", "number", "15", 'min="0" max="60" step="0.5"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid result-grid--quad" id="pay-results">
        <div class="result primary"><span class="result-label">Take-home per period</span><b id="pay-net">—</b><small>after tax and deductions</small></div>
        <div class="result"><span class="result-label">Take-home per year</span><b id="pay-net-year">—</b><small>what actually lands in your account</small></div>
        <div class="result"><span class="result-label">Tax + social security</span><b id="pay-deducted">—</b><small>per period</small></div>
        <div class="result"><span class="result-label">Employer cost per year</span><b id="pay-employer-cost">—</b><small>what the company spends</small></div>
      </div>
      <table class="calc-table" id="pay-breakdown">
        <tbody>
          <tr><td>Gross per period</td><td id="pay-b-gross">—</td></tr>
          <tr><td>Income tax</td><td id="pay-b-tax">—</td></tr>
          <tr><td>Social security</td><td id="pay-b-ss">—</td></tr>
          <tr><td>Other deductions</td><td id="pay-b-other">—</td></tr>
          <tr class="strong"><td>Net take-home per period</td><td id="pay-b-net">—</td></tr>
          <tr><td>Effective take-home rate</td><td id="pay-b-eff">—</td></tr>
          <tr><td>Annual gross</td><td id="pay-b-gross-year">—</td></tr>
          <tr><td>Annual take-home</td><td id="pay-b-net-year">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Flat rates are an estimate — brackets, allowances and caps move the real
      number. Use this as a planning figure, then confirm with your payroll provider.</p>
    </div>
  </div>
</div>
""",
        "js": "payroll",
    },

    # ================================================================== 2 vat
    {
        "slug": "vat-calculator",
        "name": "VAT / Sales Tax Calculator",
        "tagline": "Add, extract or reverse VAT and sales tax with the right rate for any country.",
        "category": "finance",
        "description": (
            "Calculate VAT, GST or sales tax in both directions. Enter an amount, choose whether "
            "the tax is added on top or already included, and get the net amount, the tax and the "
            "gross total instantly. Includes standard rates for the EU, the UK, the US, Australia, "
            "Canada, India and China, plus reverse-charge handling for B2B invoices."
        ),
        "how_to": [
            "Type the amount you have — the price before tax, or the price the customer actually pays.",
            "Choose <em>Add tax to net</em>, <em>Extract tax from gross</em>, or <em>VAT inclusive</em>.",
            "Pick a country preset to load the standard rate, or type your own rate.",
            "Tick <em>Reverse charge</em> when you invoice another business with a valid VAT number.",
            "Read the net, tax and gross figures and copy them straight onto your invoice.",
        ],
        "explain": (
            "<p>Adding tax to a net price is the easy direction — the tax is simply "
            "<code>net × rate</code>. Extracting tax from a gross price is the one people get "
            "wrong, because the tax is calculated on the net amount that is <em>inside</em> the "
            "gross figure, not on the gross figure itself:</p>"
            "<p><code>net = gross ÷ (1 + rate)</code><br>"
            "<code>tax = gross − net</code></p>"
            "<p>For a €120 invoice at 20% VAT, the net is €100 and the VAT is €20 — not €24. "
            "Retail prices in most European countries are quoted VAT-inclusive, so this is the "
            "calculation you need when someone tells you the price they paid.</p>"
            "<p>Under the reverse charge mechanism, a business registered for VAT charges VAT to "
            "its business customers and then accounts for that VAT itself. The invoice still "
            "shows the VAT rate and amount, but the customer pays net only and the amount appears "
            "on both VAT returns.</p>"
        ),
        "when": (
            "<p>Use it to quote a price with tax, to split a tax-inclusive shelf price into net "
            "and tax for your books, or to check that the VAT on an invoice you received matches "
            "the rate that applies in your country. If you invoice in a currency other than your "
            "own, remember that the rate is the one of <em>your</em> country unless the customer "
            "is outside the EU, in which case the rate follows the customer's location.</p>"
        ),
        "faq": [
            (
                "Why does extracting VAT from a gross price give a smaller tax figure?",
                "Because VAT is a percentage of the net price, not of the gross price. A €120 "
                "gross amount at 20% contains €100 net, so the tax inside it is €20.",
            ),
            (
                "Which rate should I use for my invoice?",
                "Use the standard rate of your country for most B2B sales. Reduced rates usually "
                "apply to specific goods such as food, books or transport, and reverse charge "
                "applies when you supply a VAT-registered business outside your country.",
            ),
            (
                "Does a sales tax work the same way as VAT?",
                "The arithmetic is identical — a percentage added to a net price. The difference is "
                "in the administration: US sales tax is charged at the point of sale by the "
                "retailer and is not recoverable in the way input VAT is.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="vat-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="vat-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Amount</h3>
        {f("Amount", "vat-amount", "number", "1000", 'min="0" step="0.01"')}
        {sf("What does the amount represent?", "vat-mode",
            [("Net — add tax on top", "net"), ("Gross — extract tax from it", "gross")], "net")}
      </div>
      <div class="form-section">
        <h3 class="form-h">Rate</h3>
        {sf("Country preset", "vat-country",
            [("Germany (19%)", "19"), ("France (20%)", "20"), ("UK (20%)", "20"),
             ("Ireland (23%)", "23"), ("Spain (21%)", "21"), ("Italy (22%)", "22"),
             ("Netherlands (21%)", "21"), ("Poland (23%)", "23"), ("Sweden (25%)", "25"),
             ("United States — sales tax (7.25%)", "7.25"), ("Canada (5%)", "5"),
             ("Australia (10%)", "10"), ("India (18%)", "18"), ("China (13%)", "13"),
             ("Custom rate", "custom")], "custom")}
        {f("Tax rate (%)", "vat-rate", "number", "20", 'min="0" max="99" step="0.01"')}
        <label class="field check"><input type="checkbox" id="vat-reverse">
          <span class="field-label">Reverse charge (B2B, VAT-exempt buyer)</span></label>
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid result-grid--quad" id="vat-results">
        <div class="result primary"><span class="result-label">Gross total</span><b id="vat-gross">—</b><small>what the customer pays</small></div>
        <div class="result"><span class="result-label">Net amount</span><b id="vat-net">—</b><small>before tax</small></div>
        <div class="result"><span class="result-label">Tax amount</span><b id="vat-tax">—</b><small>to account for</small></div>
        <div class="result"><span class="result-label">Tax as % of gross</span><b id="vat-share">—</b><small>of the final price</small></div>
      </div>
      <table class="calc-table" id="vat-breakdown">
        <tbody>
          <tr><td>Amount entered</td><td id="vat-b-input">—</td></tr>
          <tr><td>Rate applied</td><td id="vat-b-rate">—</td></tr>
          <tr><td>Net amount</td><td id="vat-b-net">—</td></tr>
          <tr><td>Tax</td><td id="vat-b-tax">—</td></tr>
          <tr class="strong"><td>Total</td><td id="vat-b-gross">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">The country preset only loads a rate — it does not change your tax
      obligations. Check the rate that applies where you are registered.</p>
    </div>
  </div>
</div>
""",
        "js": "vat",
    },

    # ============================================================= 3 overtime
    {
        "slug": "overtime-pay-calculator",
        "name": "Overtime Pay Calculator",
        "tagline": "Work out what overtime actually pays, including double time and weekend premiums.",
        "category": "career",
        "description": (
            "Calculate your overtime pay in minutes. Enter your hourly rate, the hours you work "
            "in a normal week and how many of those hours are overtime or double time, and see "
            "the extra money, your true weekly pay and your effective hourly rate. Covers the "
            "common 1.5x and 2x overtime rules, weekend premiums and salaried overtime."
        ),
        "how_to": [
            "Enter your base hourly rate.",
            "Enter your regular hours per week and how many extra hours you work.",
            "Set the overtime multiplier — 1.5 for time-and-a-half, 2 for double time.",
            "Add double-time hours and any weekend or holiday premium.",
            "Compare the effective hourly rate with your base rate to see the real premium.",
        ],
        "explain": (
            "<p>Overtime pay is the base rate multiplied by a multiplier:</p>"
            "<p><code>overtime pay = overtime hours × hourly rate × multiplier</code></p>"
            "<p>The part people miscalculate is the <em>effective</em> rate. If you work 40 hours "
            "at $25 and 10 hours of overtime at time-and-a-half, you earn $1,000 + $375 = $1,375 "
            "across 50 hours — an effective rate of $27.50, not $37.50. Overtime premium is only "
            "worth a 10% uplift per overtime hour.</p>"
            "<p>Note that in many jurisdictions overtime is calculated on a weekly or daily basis, "
            "and salaried employees above a certain grade may be exempt. This tool shows the "
            "arithmetic; it does not check the law for your country.</p>"
        ),
        "when": (
            "<p>Use it to check whether overtime is worth taking, to estimate your income in a "
            "month with unusually heavy weeks, and to sanity-check a timesheet you have just "
            "filled in. If you are salaried with an overtime clause, convert your annual salary "
            "to an hourly rate first with the "
            "<a href=\"/tools/freelance-rate-calculator/\">rate calculator</a>, then feed that "
            "number in here.</p>"
        ),
        "faq": [
            (
                "Is time-and-a-half really only worth 10% more per hour?",
                "Per overtime hour, yes — 1.5× $25 is $37.50 against $25. But spread across a "
                "week where your straight-time rate was low, the blended rate moves much less. "
                "The effective rate in the results shows the blended figure.",
            ),
            (
                "Does this calculator handle salaried overtime?",
                "You can use it: enter your salary converted to an hourly rate as the base rate, "
                "then add the hours you worked beyond the contractual week. The result is your "
                "total pay including the overtime.",
            ),
            (
                "What is a weekend premium?",
                "An extra flat percentage on top of the rate for hours worked on a Saturday or "
                "Sunday. Enter the weekend hours in the overtime box with a multiplier that "
                "matches the premium your contract uses — for example 1.25 for a 25% premium.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="overtime-pay-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="ot-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">Base</h3>
        {f("Hourly rate", "ot-rate", "number", "25", 'min="0" step="0.5"')}
        {f("Regular hours per week", "ot-regular", "number", "40", 'min="0" step="0.5"')}
        {f("Weeks per year", "ot-weeks", "number", "52", 'min="1" max="52" step="1"')}
      </div>
      <div class="form-section">
        <h3 class="form-h">Extra hours</h3>
        {f("Overtime hours per week", "ot-extra", "number", "8", 'min="0" step="0.5"')}
        {f("Overtime multiplier", "ot-mult", "number", "1.5", 'min="1" max="4" step="0.05"')}
        {f("Double-time hours per week", "ot-double", "number", "0", 'min="0" step="0.5"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid result-grid--quad" id="ot-results">
        <div class="result primary"><span class="result-label">Total per week</span><b id="ot-total">—</b><small>including overtime</small></div>
        <div class="result"><span class="result-label">Effective hourly rate</span><b id="ot-effective">—</b><small>across all hours worked</small></div>
        <div class="result"><span class="result-label">Overtime premium</span><b id="ot-premium">—</b><small>extra earned per week</small></div>
        <div class="result"><span class="result-label">Annual pay</span><b id="ot-year">—</b><small>at this pattern</small></div>
      </div>
      <table class="calc-table" id="ot-breakdown">
        <tbody>
          <tr><td>Straight-time pay</td><td id="ot-b-base">—</td></tr>
          <tr><td>Overtime pay</td><td id="ot-b-ot">—</td></tr>
          <tr><td>Double-time pay</td><td id="ot-b-dt">—</td></tr>
          <tr class="strong"><td>Total per week</td><td id="ot-b-total">—</td></tr>
          <tr><td>Total hours worked</td><td id="ot-b-hours">—</td></tr>
          <tr><td>Effective hourly rate</td><td id="ot-b-eff">—</td></tr>
          <tr><td>Monthly average</td><td id="ot-b-month">—</td></tr>
          <tr><td>Annual total</td><td id="ot-b-year">—</td></tr>
        </tbody>
      </table>
      <p class="tool-hint">Overtime rules differ by country and by employment grade — check your
      contract or local law before relying on a specific multiplier.</p>
    </div>
  </div>
</div>
""",
        "js": "overtime",
    },

    # ================================================================= 4 loan
    {
        "slug": "loan-payment-calculator",
        "name": "Loan Payment Calculator",
        "tagline": "See the real monthly cost of a loan, the total interest, and what extra payments save.",
        "category": "finance",
        "description": (
            "Calculate the monthly payment on a loan or mortgage, the total interest you will pay "
            "over the life of the deal, and the payoff date. Add an extra monthly payment to see "
            "exactly how many months and how much interest it saves. Includes an amortization "
            "breakdown for the first year."
        ),
        "how_to": [
            "Enter the loan amount you are borrowing.",
            "Enter the annual interest rate and the term in years.",
            "Set how many payments a year the lender takes — 12 for monthly, 26 for fortnightly.",
            "Add any extra monthly amount you could put towards the principal.",
            "Compare the total interest with and without the extra payment.",
        ],
        "explain": (
            "<p>The monthly payment uses the standard amortisation formula:</p>"
            "<p><code>payment = P × r ÷ (1 − (1 + r)^−n)</code></p>"
            "<p>where <em>P</em> is the principal, <em>r</em> is the periodic interest rate "
            "(annual rate ÷ payments per year) and <em>n</em> is the total number of payments. "
            "For a €200,000 loan at 5.5% over 30 years with monthly payments, that works out at "
            "€1,135 per month.</p>"
            "<p>Early in the schedule almost every euro of the payment is interest, because the "
            "balance is large. Toward the end, the payment is mostly principal. This is why an "
            "extra payment made in year one saves far more than the same payment made in year "
            "twenty-five.</p>"
        ),
        "when": (
            "<p>Use it to compare a mortgage offer from two lenders, to check whether a shorter "
            "term is affordable, and to see whether an overpayment is worth the early-repayment "
            "fees your bank charges. If you are running a business rather than a household, the "
            "<a href=\"/tools/break-even-calculator/\">break-even calculator</a> is the companion "
            "tool: it tells you how much extra revenue the loan needs to carry.</p>"
        ),
        "faq": [
            (
                "Does this include fees, insurance or early repayment charges?",
                "No. It calculates the loan itself. Add mortgage insurance, arrangement fees or "
                "guarantee costs on top of the principal if they apply to you, and treat any "
                "early-repayment fee as a cost of the extra-payment option.",
            ),
            (
                "What is the difference between a fixed and a variable rate here?",
                "The maths is identical — only the rate changes over time. With a variable rate, "
                "re-run the calculation with the expected rate increase to see how the payment "
                "and the payoff date change.",
            ),
            (
                "How much does an extra €100 a month save?",
                "On a typical 30-year mortgage it removes several years from the term and tens of "
                "thousands in interest, because every extra euro goes straight against the "
                "principal. The results panel shows the exact saving for your numbers.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="loan-payment-calculator">
  <div class="tool-grid">
    <form class="tool-form" id="loan-form" autocomplete="off">
      <div class="form-section">
        <h3 class="form-h">The loan</h3>
        {f("Amount borrowed", "loan-principal", "number", "200000", 'min="0" step="1000"')}
        {f("Annual interest rate (%)", "loan-rate", "number", "5.5", 'min="0" max="40" step="0.01"')}
        {f("Term (years)", "loan-term", "number", "30", 'min="1" max="50" step="1"')}
      </div>
      <div class="form-section">
        <h3 class="form-h">Repayment</h3>
        {sf("Payments per year", "loan-freq", [("Monthly (12)", "12"), ("Fortnightly (26)", "26"),
                                               ("Quarterly (4)", "4"), ("Weekly (52)", "52")], "12")}
        {f("Extra payment per period", "loan-extra", "number", "0", 'min="0" step="10"')}
      </div>
    </form>
    <div class="tool-out">
      <div class="result-grid result-grid--quad" id="loan-results">
        <div class="result primary"><span class="result-label">Payment per period</span><b id="loan-payment">—</b><small>principal + interest</small></div>
        <div class="result"><span class="result-label">Total interest</span><b id="loan-interest">—</b><small>over the whole term</small></div>
        <div class="result"><span class="result-label">Total repaid</span><b id="loan-total">—</b><small>principal + interest</small></div>
        <div class="result"><span class="result-label">Interest saved by extra</span><b id="loan-saved">—</b><small>versus paying it off slowly</small></div>
      </div>
      <table class="calc-table" id="loan-breakdown">
        <tbody>
          <tr><td>Payment per period</td><td id="loan-b-pay">—</td></tr>
          <tr><td>Periods to pay off</td><td id="loan-b-n">—</td></tr>
          <tr><td>Payoff time</td><td id="loan-b-date">—</td></tr>
          <tr><td>Interest in the first year</td><td id="loan-b-y1">—</td></tr>
          <tr><td>Principal in the first year</td><td id="loan-b-y1p">—</td></tr>
          <tr class="strong"><td>Total interest</td><td id="loan-b-interest">—</td></tr>
          <tr><td>Total repaid</td><td id="loan-b-total">—</td></tr>
          <tr><td>Time saved by extra payment</td><td id="loan-b-saved">—</td></tr>
        </tbody>
      </table>
      <h3 class="form-h" style="margin-top:20px">First 12 periods</h3>
      <table class="calc-table calc-table--amort" id="loan-amort">
        <thead><tr><th>#</th><th>Payment</th><th>Interest</th><th>Principal</th><th>Balance</th></tr></thead>
        <tbody></tbody>
      </table>
      <p class="tool-hint">Interest is estimated on the remaining balance each period, which is
      what most lenders do. Ask the lender for the exact schedule before you sign.</p>
    </div>
  </div>
</div>
""",
        "js": "loan",
    },

    # ================================================================== 5 json
    {
        "slug": "json-formatter",
        "name": "JSON Formatter & Validator",
        "tagline": "Format, minify and validate JSON, with the exact line and column of any error.",
        "category": "devops",
        "description": (
            "Format messy JSON into clean, indented code, minify it back to a single line, or "
            "validate it and find out exactly where it breaks. Shows the error position, the "
            "number of keys, the nesting depth and the structure summary — all inside your "
            "browser, so API responses never leave your machine."
        ),
        "how_to": [
            "Paste your JSON into the input box, or press <em>Load sample</em> to see the format.",
            "Press <em>Format</em> for pretty-printed output with two-space indentation.",
            "Press <em>Minify</em> to strip all whitespace for API requests.",
            "If the JSON is invalid, the error message tells you the line and column to look at.",
            "Press <em>Copy</em> to put the result on your clipboard.",
        ],
        "explain": (
            "<p>JSON is a strict format, and the two rules people trip over most often are "
            "<strong>trailing commas</strong> and <strong>single quotes</strong>. Neither is "
            "allowed, and both produce a parse error rather than a helpful message.</p>"
            "<p>The validator parses the input with the browser's own JSON parser, which means "
            "the result matches exactly what your server will do with it. When it fails, the "
            "error string carries the character offset, which is converted here into a line and "
            "column number so you can jump straight to the problem.</p>"
            "<p>The structure summary counts objects, arrays, keys and the deepest nesting level — "
            "useful when you are eyeballing a large API response before you start working with "
            "it.</p>"
        ),
        "when": (
            "<p>Use it when an API returns a wall of one-line JSON and you need to read it, when "
            "you are debugging a webhook payload, or when a request body fails validation and "
            "you need to know which field is malformed. Because everything happens locally, it is "
            "also the safe place to inspect a payload that contains customer data — nothing is "
            "uploaded or logged.</p>"
        ),
        "faq": [
            (
                "Is my JSON sent to a server?",
                "No. The parsing happens entirely in your browser with the built-in JSON parser. "
                "Nothing is uploaded, stored or logged, so it is safe to paste API responses that "
                "contain credentials.",
            ),
            (
                "What is the most common JSON error?",
                "A trailing comma before a closing brace or bracket. If you have just added or "
                "removed a field, that is the first thing to check.",
            ),
            (
                "How big a file can I paste?",
                "There is no server-side limit because there is no server. Very large payloads "
                "will format more slowly because the browser has to build a full string tree — "
                "for files of several megabytes, minifying is usually the faster operation.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="json-formatter">
  <div class="tool-grid tool-grid--stack">
    <div class="tool-form">
      <div class="json-toolbar">
        {btn("Format", "json-format", "small")}
        {btn("Minify", "json-minify", "small")}
        {btn("Validate", "json-validate", "small")}
        {btn("Copy", "json-copy", "small")}
        {btn("Clear", "json-clear", "small")}
        {btn("Load sample", "json-sample", "ghost")}
      </div>
      <label class="field field--wide">
        <span class="field-label">Your JSON</span>
        <textarea id="json-input" rows="10" spellcheck="false"
          placeholder='{{"name":"ToolNest","tools":16,"free":true}}'></textarea>
      </label>
    </div>
    <div class="tool-out">
      <div class="json-status" id="json-status">Paste some JSON to get started.</div>
      <label class="field field--wide">
        <span class="field-label">Result</span>
        <textarea id="json-output" rows="12" spellcheck="false" readonly></textarea>
      </label>
      <div class="result-grid" id="json-stats">
        <div class="result"><span class="result-label">Valid JSON</span><b id="json-valid">—</b><small>parse status</small></div>
        <div class="result"><span class="result-label">Keys</span><b id="json-keys">—</b><small>total properties</small></div>
        <div class="result"><span class="result-label">Max depth</span><b id="json-depth">—</b><small>nesting levels</small></div>
        <div class="result"><span class="result-label">Size</span><b id="json-size">—</b><small>characters</small></div>
      </div>
    </div>
  </div>
</div>
""",
        "js": "json",
    },

    # ============================================================ 6 word count
    {
        "slug": "word-counter",
        "name": "Word Counter & Text Stats",
        "tagline": "Count words, characters and sentences, then check reading time and keyword density.",
        "category": "productivity",
        "description": (
            "Count words, characters, sentences and paragraphs as you type, with reading time, "
            "speaking time and the most frequent keywords. Also handy for checking meta "
            "descriptions, titles and alt text against the length limits search engines and social "
            "platforms actually apply."
        ),
        "how_to": [
            "Type or paste your text into the box.",
            "Watch the live counts for words, characters, sentences and paragraphs.",
            "Check the reading time and speaking time for an accurate estimate.",
            "Use the keyword list to remove repeated words or spot what your copy is actually about.",
            "Use the length checkers below to confirm a title or meta description fits.",
        ],
        "explain": (
            "<p>Word counting is more subtle than it looks. This counter splits on whitespace, "
            "so <em>don't</em> counts as one word and <em>well-known</em> counts as one — the "
            "same rule most word processors use. A token like <em>30-minute</em> is also a single "
            "word, so the count can sit slightly below what a word processor reports on the same "
            "text.</p>"
            "<p>Reading time is based on an average of 225 words per minute for adults reading "
            "silently, and speaking time on 130 words per minute, which is a measured pace for "
            "presentations and voice-over.</p>"
            "<p>Keyword frequency ignores common words such as <em>the</em>, <em>and</em> and "
            "<em>is</em>, so the list shows the words that carry your meaning rather than the "
            "words that hold the sentence together.</p>"
        ),
        "when": (
            "<p>Use it when you are writing web copy and need to hit a length target, when you "
            "are checking that a meta description is not going to be truncated in search results, "
            "or when you are preparing a script for a video or podcast and need a duration "
            "estimate. Title and meta length targets are listed in the panel below the editor.</p>"
        ),
        "faq": [
            (
                "Does it count the words in the output panel too?",
                "No. Only the text in the editor is counted, so formatting or copying results "
                "around never changes the numbers.",
            ),
            (
                "How accurate is the reading time?",
                "It assumes 225 words per minute, which is the standard estimate for silent "
                "reading of non-technical English. Dense or unfamiliar material reads slower, so "
                "treat it as a floor rather than a promise.",
            ),
            (
                "Is there a limit on how much text I can paste?",
                "No practical one. The counting runs on every keystroke in the browser, so "
                "extremely large documents may feel slightly slower than a native editor.",
            ),
        ],
        "html": f"""
<div class="tool" data-tool="word-counter">
  <div class="tool-grid tool-grid--stack">
    <div class="tool-form">
      <label class="field field--wide">
        <span class="field-label">Your text</span>
        <textarea id="wc-text" rows="12" spellcheck="true"
          placeholder="Paste or type your text here…"></textarea>
      </label>
    </div>
    <div class="tool-out">
      <div class="result-grid" id="wc-results">
        <div class="result primary"><span class="result-label">Words</span><b id="wc-words">0</b><small>whitespace separated</small></div>
        <div class="result"><span class="result-label">Characters</span><b id="wc-chars">0</b><small>with spaces</small></div>
        <div class="result"><span class="result-label">Characters without spaces</span><b id="wc-nospace">0</b><small>for meta descriptions</small></div>
        <div class="result"><span class="result-label">Sentences</span><b id="wc-sentences">0</b><small>split on . ! ?</small></div>
      </div>
      <table class="calc-table" id="wc-breakdown">
        <tbody>
          <tr><td>Paragraphs</td><td id="wc-paras">0</td></tr>
          <tr><td>Unique words</td><td id="wc-unique">0</td></tr>
          <tr><td>Average word length</td><td id="wc-avg">0</td></tr>
          <tr><td>Reading time</td><td id="wc-read">0 min</td></tr>
          <tr><td>Speaking time</td><td id="wc-speak">0 min</td></tr>
          <tr><td>Longest word</td><td id="wc-longest">—</td></tr>
        </tbody>
      </table>
      <h3 class="form-h" style="margin-top:20px">Most frequent keywords</h3>
      <table class="calc-table" id="wc-keywords">
        <thead><tr><th>Word</th><th>Count</th><th>Density</th></tr></thead>
        <tbody></tbody>
      </table>
      <h3 class="form-h" style="margin-top:20px">Length checkers</h3>
      <table class="calc-table" id="wc-limits">
        <tbody>
          <tr><td>SEO title (≤ 60 characters)</td><td id="wc-title">0 / 60</td></tr>
          <tr><td>Meta description (≤ 155 characters)</td><td id="wc-meta">0 / 155</td></tr>
          <tr><td>Alt text (≤ 125 characters)</td><td id="wc-alt">0 / 125</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
""",
        "js": "words",
    },
]
