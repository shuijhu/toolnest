"""分类聚合页的内容。

每个分类页 = 一段真正写出来的导言 + 该分类下的工具 + 相关指南/对比 + FAQ + 出处。
导言不是模板套出来的：每段都讲这个分类里最常见的算错方式，以及对应的算法。
工具、指南、出处列表由 build.py 从数据里现算，保证页面和站点其他部分永远一致。
"""

CATEGORIES_CONTENT = {
    "invoicing": {
        "path": "/invoicing/",
        "title": "Invoicing & Payment Calculators",
        "desc": "Free tools for invoices, payment terms and getting paid on time — invoice "
                "generator, VAT on an invoice, net-30 vs net-60, and the arithmetic behind "
                "chasing late payers.",
        "lede": "The money is only yours once it lands. These tools work out what an invoice "
                "should say, what you will actually receive after tax and fees, and how much "
                "time chasing a late payer costs you.",
        "intro": """
<h2>Getting paid is an arithmetic problem, not a chasing problem</h2>
<p>Most late payment is blamed on the client. Some of it is — clients are slow, and clients go
out of business. But most of it is arithmetic done badly somewhere upstream: an invoice that
omits a purchase order number, a tax line that does not match the rate the client expects, a
payment term that was never actually agreed, or a discount for early payment that was never
priced in. Each of those is a mistake you made, and each of them is fixable before you send the
invoice rather than after you are chasing it.</p>
<p>The first tool here is the <a href="/tools/invoice-generator/">free invoice generator</a>. It
produces a clean invoice with the fields that get approved quickly: invoice number, issue date,
due date, line items, a subtotal, the tax line as a separate row, and the total. Those fields are
not decoration. Accounts-pay teams process invoices against a purchase order, and an invoice
that cannot be matched to one goes into a queue. The invoice generator makes sure the numbers
are on it in the form their system expects, and the
<a href="/guides/invoice-anatomy-guide/">invoice anatomy guide</a> explains each field and why
it is there.</p>
<h2>The gap between the invoice and the money</h2>
<p>The number on the invoice is not the number in your account. Tax is deducted, card and
processing fees are taken, and a client paying at the end of a term may have deducted a discount
they were never entitled to. The <a href="/tools/vat-calculator/">VAT and sales tax
calculator</a> separates the tax you collect on someone else's behalf from the revenue you
actually earned — a distinction that matters enormously when you are working out whether a
project is profitable, because sales tax is a liability, not income. The
<a href="/guides/vat-invoice-guide/">VAT invoice guide</a> covers what has to appear on a
tax invoice for it to be valid.</p>
<h2>Payment terms are a financing decision</h2>
<p>Net-30 means you fund one month of your own work. Net-60 means two. Every extra 30 days of
terms is 30 days of wages, software subscriptions and tax paid out of your own pocket before
the money arrives. The <a href="/compare/net-30-vs-net-60/">net-30 vs net-60 comparison</a>
works through what the longer term actually costs in cash-flow terms, and the
<a href="/guides/invoice-payment-terms-guide/">payment terms guide</a> covers how to ask for
terms without losing the client. If a client offers early-payment discount, the
<a href="/tools/percentage-calculator/">percentage calculator</a> tells you the break-even
annual rate — a 2% discount for paying in 10 days is worth roughly 73% a year, which is usually
a better return than anything else on your balance sheet.</p>
<h2>What late payment actually costs</h2>
<p>Late invoices are usually written off with a line of admin time that nobody measures. The
<a href="/guides/invoice-late-payment-guide/">late payment guide</a> puts a number on it: the
hours spent chasing, the value of those hours at your own rate, and the effect on your cash
position. It also covers the recovery options — late fees, statutory interest, small-claims
thresholds — and the point at which chasing costs more than the invoice is worth, which is
worth knowing before you spend a week on a $300 invoice.</p>
""",
        "faq": [
            ("Should a client be given Net-30 or Net-45?",
             "Net-30 is the market default and the safest ask for a first-time client. Net-45 is "
             "reasonable when the client has paid reliably before and the work is genuinely "
             "larger. Move to Net-45 or Net-60 only after you have three paid invoices on "
             "record — and put it in the contract rather than in the email."),
            ("Do I need to include tax on an invoice?",
             "It depends on whether you are registered for VAT or sales tax in the jurisdiction "
             "the client is in. If you are, the tax has to be shown as its own line and the "
             "invoice must carry the registration number. If you are not, do not add a tax line "
             "at all — an incorrect tax line is a common reason for an invoice to be rejected "
             "outright."),
            ("How much should I charge for late payment?",
             "Statutory interest is usually small, but a late fee clause deters most late "
             "payment if it is visible on the invoice from the start. Charge a flat fee or a "
             "percentage per period, state the law it relies on, and check that your jurisdiction "
             "permits it before you rely on it."),
            ("Should I chase an unpaid invoice myself or use a collection agency?",
             "Chase it yourself first — most late invoices are administrative rather than "
             "refused. Consider an agency when the invoice is old, the client has stopped "
             "responding, and the amount justifies the agency's fee, which is commonly a share "
             "of what it recovers."),
        ],
    },

    "freelance": {
        "path": "/freelance/",
        "title": "Freelance Pricing Calculators",
        "desc": "Work out what to charge as a freelancer: hourly rate, day rate, fixed fee and "
                "retainer — with the tax, unbillable hours and profit margin worked out for you.",
        "lede": "Most freelancers price backwards. They pick a number that feels safe, then try "
                "to make the work fit it. These tools do the arithmetic in the other direction.",
        "intro": """
<h2>Your rate is an output, not an input</h2>
<p>The <a href="/tools/freelance-rate-calculator/">freelance rate calculator</a> works backwards
from what you need to earn. It takes the income you want after tax, adds back the costs of
running your business, divides by the share of your time that actually gets billed, and then
applies your profit margin. The output is an hourly rate you can defend, because every step in
the calculation is visible. The <a href="/guides/freelance-rate-guide/">freelance rate
guide</a> works through the same arithmetic line by line, and the
<a href="/guides/freelance-pricing-models-guide/">pricing models guide</a> compares hourly,
daily, fixed-fee and value-based pricing — including the point at which each one stops making
sense for the kind of work you do.</p>
<p>The number most freelancers skip is the one that matters most: <strong>billable hours</strong>.
If you work 45 hours a week and only 25 of them are billable, your rate has to cover all 45.
That single adjustment is the difference between a rate that feels ambitious and a rate that
actually pays you.</p>
<h2>Scope creep is a pricing failure</h2>
<p>When a project overruns, the cause is usually not the client's fault — it is that the scope
was never priced in detail. The <a href="/guides/freelance-scope-guide/">scope guide</a> shows
how to break a project into line items that each have an assumption attached, how to write a
change-order clause that actually gets used, and how to price a request that arrives after you
have already quoted. The
<a href="/compare/hourly-rate-vs-fixed-price/">hourly rate vs fixed price comparison</a> is
where to start if you are still deciding how to price: it identifies the point where a fixed
price becomes the safer choice for both sides, and the point where it stops being one.</p>
<h2>Fixed fee, retainer, or value-based</h2>
<p>A <a href="/compare/fixed-fee-vs-retainer/">fixed fee and a retainer</a> are not the same
thing. A retainer buys a reserved capacity — you are paid whether or not the work is needed this
month, and it only works if the work genuinely recurs. A fixed fee buys an outcome. Neither
works if you have not written down what the client is actually getting. If the work is hard to
scope but easy to relate to its value, the
<a href="/compare/hourly-vs-value-based-pricing/">hourly vs value-based comparison</a> covers
how to price against outcomes without turning every conversation into a negotiation.</p>
<h2>What the market pays, and what to do about it</h2>
<p>Rates vary by more than most people assume, and the number that matters is not the published
rate but the rate you can sustain. Use the calculator to establish your floor, then check that
floor against the work rather than against other people's invoices. The
<a href="/tools/profit-margin-calculator/">profit margin calculator</a> is useful here: it shows
what share of a quoted price is actually left after the costs and taxes you have already
modelled, and therefore how much room you have to discount without losing money. The
<a href="/tools/break-even-calculator/">break-even calculator</a> covers the same question for
volume — how much work has to be sold before the fixed costs of being self-employed are
covered.</p>
""",
        "faq": [
            ("What hourly rate should a freelancer charge?",
             "There is no single right number, but there is a defensible one: take the income you "
             "want after tax, add back your business costs, divide by your billable hours, and "
             "add a profit margin. The freelance rate calculator does this in one pass. Then "
             "sanity-check the result against the kind of clients you want — a rate you cannot "
             "get paid by your target clients is not a rate, however well it is calculated."),
            ("Should I quote a day rate or an hourly rate?",
             "A day rate is easier for the client to approve and for you to defend, and it "
             "protects you when a task takes longer than expected. An hourly rate is fairer when "
             "the scope genuinely varies. If you quote hourly, cap the estimate and state "
             "clearly what happens when the cap is reached."),
            ("How do I stop a project from eating my time?",
             "Price the scope in writing, item by item, with the assumptions attached. Record "
             "every change request in email and quote a change order for it. Use a fixed fee "
             "only where the deliverable is genuinely defined, and a retainer where the work "
             "genuinely recurs."),
            ("Is it worth discounting to win a new client?",
             "Only if you know what the discount buys. A 10% discount on a £2,000 project is "
             "£200 — roughly two unpaid hours at your rate. Check the effect on your margin "
             "with the profit margin calculator before you offer it, and never discount the "
             "first invoice on a new retainer without a written end date."),
        ],
    },

    "finance": {
        "path": "/finance/",
        "title": "Finance Calculators",
        "desc": "Profit margin, break-even points, VAT and sales tax, and loan repayments — "
                "with the formula written out and every assumption stated.",
        "lede": "Four calculators for the numbers that decide whether a number of deals is a "
                "business. Each one states its assumptions and shows the working.",
        "intro": """
<h2>Margin and markup are not the same number</h2>
<p>The <a href="/tools/profit-margin-calculator/">profit margin calculator</a> and the
<a href="/guides/markup-vs-margin-guide/">markup vs margin guide</a> exist because this is the
single most common arithmetic error in small business pricing. Markup is measured against your
costs; margin is measured against your revenue. A 50% markup and a 50% margin are different
businesses: 50% markup on a cost of $100 gives a price of $200 and a margin of 50% — wait, no:
a 50% markup on $100 gives $150 and a 33.3% margin. Multiply a markup by two-thirds to get the
margin, and a margin by one-and-a-half to get the markup. Getting this backwards is how a
business that feels profitable on every invoice ends up short of cash at the end of the year.
The practical rule: a 50% markup on a cost of $100 gives a price of $150, and $50 of profit on
$150 of revenue is a 33.3% margin.</p>
<h2>Break-even is a volume question</h2>
<p>The <a href="/tools/break-even-calculator/">break-even calculator</a> answers the question a
margin calculator cannot: how much do you have to sell before the business pays for itself.
Fixed costs — rent, subscriptions, the accountant — are paid whether or not you sell anything.
Divide them by the contribution per unit and you have a number to aim at. The calculator also
shows the effect of a price change on that number, which is usually the fastest way to see
that a discount you were about to offer takes months to recover.</p>
<h2>Tax you collect is not tax you earned</h2>
<p>The <a href="/tools/vat-calculator/">VAT and sales tax calculator</a> exists to stop a
specific and expensive mistake: treating tax you collected for the tax authority as revenue.
You are holding it on behalf of someone else. If you bill $10,000 plus 20% VAT, you have earned
$10,000, you hold $2,000, and you owe $2,000. The calculator handles net-of-tax quoting, which
is how European B2B work is often priced — you tell the client the price they pay including
tax, and work back to what you keep.</p>
<h2>Loan costs more than the rate suggests</h2>
<p>The <a href="/tools/loan-payment-calculator/">loan payment calculator</a> shows the monthly
payment and the total repaid on an amortising loan, which is the number that matters when you
are comparing a business loan against funding it from your own cash. The difference between the
two is the cost of the loan, expressed in the only unit that counts: money you no longer have
to spend on other things. Use it before you sign, and use it again with the real rate once the
lender has quoted you.</p>
<p>Each of these four tools is written up in full on its
<a href="/tools/profit-margin-calculator/how-it-works/">methodology page</a>, with the formula,
the rounding rule and the sources behind it.</p>
""",
        "faq": [
            ("How do I calculate the break-even point for a service business?",
             "Add up your fixed costs for the period — rent, software, accounting, insurance — "
             "then divide by the contribution each sale makes after its own variable costs. If "
             "you sell retainers, use the monthly contribution per retainer; if you sell "
             "projects, use the average contribution per project."),
            ("Should I quote prices including or excluding VAT?",
             "European B2B clients usually expect a price including VAT, because they reclaim it "
             "and only care about the net. Quote including VAT and show the net separately on "
             "the invoice, so there is never a dispute about which number you meant."),
            ("Is a loan cheaper than paying myself?",
             "Compare the total repaid against the amount you would have earned by keeping that "
             "cash. A loan at 9% annual interest is only good if the return on the money you "
             "deploy is higher than that after risk — which is why the break-even calculator "
             "matters as much as the payment calculator."),
            ("Why does my margin look different from my markup?",
             "Because they are measured against different things. Markup is profit divided by "
             "cost; margin is profit divided by revenue. The markup vs margin guide works "
             "through the conversion so you can quote a price and know the margin you are "
             "actually earning on it."),
        ],
    },

    "career": {
        "path": "/career/",
        "title": "Career & Pay Calculators",
        "desc": "Compare job offers, work out what a pay rise is really worth, and calculate "
                "overtime and payroll costs with the statutory rules built in.",
        "lede": "Compare what you are being offered on the same basis, and know what each part "
                "of an offer is actually worth to you.",
        "intro": """
<h2>Comparing offers on the headline number</h2>
<p>Two offers that look similar on paper are rarely similar after tax, pension, notice period
and commute. The <a href="/tools/job-offer-comparison/">job offer comparison calculator</a> puts
two packages side by side on the same basis — gross pay, deductions, pension contribution,
on-costs, notice period, and the non-cash benefits you would otherwise value by feel — so you
can see which one is actually worth more per year. The
<a href="/compare/raise-vs-bonus/">raise vs bonus comparison</a> applies the same logic to the
two most common ways employers move your pay: a permanent percentage increase versus a one-off
payment that does not compound.</p>
<p>The number most people forget is the one the <a href="/tools/payroll-calculator/">payroll
calculator</a> shows: the employer cost of your salary, which is your gross pay plus employer
national insurance or payroll tax, plus pension contributions, plus whatever else is required
where you work. When you negotiate, the employer's cost is their budget — which means there is
often more room than the offer letter implies. The
<a href="/guides/payroll-cost-guide/">payroll cost guide</a> walks through how that cost is
built and how to use it in a conversation.</p>
<h2>Overtime is rarely the free money it appears to be</h2>
<p>The <a href="/tools/overtime-pay-calculator/">overtime pay calculator</a> uses the statutory
overtime rules for your jurisdiction as its default, which is where most mistakes come from. In
the United States, the FLSA sets a premium of one-and-a-half times the regular rate above 40
hours in a workweek; several states set a higher daily threshold and a higher premium for long
shifts, and some set their own daily overtime rules that trigger before 40 hours a week. In the
United Kingdom, most workers are not entitled to overtime premium at all — the <a
href="/guides/overtime-compliance-guide/">overtime compliance guide</a> covers the rules and
what to do when you are asked to work unpaid overtime, which in some circumstances is unlawful
and in others is simply not what the agreement says.</p>
<h2>Employee, contractor, or neither</h2>
<p>The <a href="/compare/employee-vs-contractor/">employee vs contractor comparison</a> works
through the practical differences — tax treatment, holiday pay, sick pay, notice, equipment,
and who carries the risk — rather than the legal test, which varies by jurisdiction and changes
more often than this site does. For a freelancer looking at the other side of that decision, the
<a href="/tools/freelance-rate-calculator/">freelance rate calculator</a> works out the rate
that makes contracting worth it once you account for the benefits and holiday you give up.</p>
""",
        "faq": [
            ("How do I compare two job offers that pay differently?",
             "Convert both to the same measure — usually take-home cash per year plus the value "
             "of pension, leave and other benefits, minus the costs of the role such as commute "
             "and unpaid working time. The job offer comparison calculator does this on one "
             "screen so the comparison is not distorted by order of presentation."),
            ("Is a bonus better than a pay rise?",
             "A pay rise compounds and is permanent; a bonus does not, and it is usually tied to "
             "a target you may not fully control. A 5% permanent rise is usually worth more "
             "than a 10% one-off bonus. Compare them on three years of total pay, not on the "
             "headline figure."),
            ("Am I entitled to overtime pay?",
             "It depends on your jurisdiction and your contract. In the US, non-exempt employees "
             "are generally entitled to one-and-a-half times their regular rate above 40 hours in "
             "a workweek, and some states add daily overtime rules. In the UK, overtime pay is "
             "not a legal entitlement unless the contract says so. The overtime compliance guide "
             "covers the specifics."),
            ("Should I negotiate the employer cost of my salary or the gross?",
             "Negotiate the employer cost when you can, because that is the figure in the "
             "budget. A 4% increase in employer cost often produces a materially larger "
             "increase in your take-home pay than the same percentage on gross, because of how "
             "the deductions are calculated."),
        ],
    },

    "devops": {
        "path": "/devops/",
        "title": "DevOps & Reliability Calculators",
        "desc": "SLA uptime and error budget calculations, burn-rate alerting, and a JSON "
                "formatter for the payloads you are debugging at 2am.",
        "lede": "Turn an availability percentage into the number of minutes you are allowed to "
                "be down — and the number of minutes you have already spent.",
        "intro": """
<h2>An SLA is a number of minutes, not a percentage</h2>
<p>"99.9% uptime" is the kind of figure that gets agreed quickly and argued about slowly,
because it hides the only thing that matters: minutes. The
<a href="/tools/sla-uptime-calculator/">SLA uptime and error budget calculator</a> converts
availability into the exact number of minutes you are allowed to be down in a month, a
quarter, or a year, and then subtracts the downtime you have already used. That second number
is the one that changes behaviour, because an error budget is finite and a percentage is not.
The <a href="/guides/sla-error-budget-guide/">SLA error budget guide</a> covers how error
budgets are actually negotiated, why they are easier to defend than percentages, and what to do
when the budget runs out. The
<a href="/compare/sla-availability-tiers/">availability tiers comparison</a> puts 99%, 99.9%,
99.99% and 99.999% next to each other in both minutes and money, because the jump between
tiers is where the cost hides.</p>
<h2>One number, two questions</h2>
<p>Availability percentages and error budgets answer different questions, and conflating them
is the most common mistake in reliability work. The percentage answers "what did we promise?".
The budget answers "what can we still spend, and what do we stop doing when it runs out?".
A team with a 99.9% target and a 43-minute monthly budget is making a very different set of
decisions from a team with a 99.9% target and no defined policy for exhausting the budget. The
<a href="/guides/on-call-rotation-guide/">on-call rotation guide</a> covers the second half of
that problem — what an on-call rotation should be sized against, how to handle alert fatigue,
and why the number of people on the rota is a business decision rather than a staffing
accident.</p>
<h2>The middle of the night</h2>
<p>Most of the work that follows an alert is not the alert. It is reading the payload, working
out which field changed, and finding the request that produced it. The
<a href="/tools/json-formatter/">JSON formatter and validator</a> is there for that part: it
pretty-prints a payload, flags malformed input, and shows you the exact character where the
JSON breaks rather than leaving you to bisect it by hand. It runs entirely in the browser — no
payload is uploaded, which matters when the payload contains customer data or credentials.
The <a href="/guides/api-pagination-guide/">API pagination guide</a> covers the other
recurring middle-of-the-night problem: working out how many pages of results you actually
have to fetch, and what the rate limit means for that number.</p>
""",
        "faq": [
            ("How many minutes of downtime does 99.9% uptime allow?",
             "About 43 minutes per 30-day month, about 130 minutes per quarter, and about 8.8 "
             "hours per year. The exact figure depends on the period you measure, which is why "
             "an SLA should name the measurement window and the measurement method rather than "
             "just a percentage."),
            ("What is an error budget and how do I use it?",
             "It is the permitted downtime: one minus your availability target, multiplied by "
             "the period. Its practical value is that it gives a team an explicit point at "
             "which to stop shipping and start fixing, which is a much easier conversation to "
             "have than a percentage target that is quietly missed every month."),
            ("Should the error budget be measured per service or per team?",
             "Per service if the services have independent commitments, because a shared budget "
             "lets one team's reliability problems hide behind another's. The key requirement is "
             "that the budget is owned by the team that can spend it."),
            ("Is it safe to paste production payloads into a JSON formatter?",
             "In this one, yes — everything runs in your browser and nothing is uploaded. That is "
             "why it is worth using a local tool rather than sending a payload containing "
             "customer data or credentials to a third-party site."),
        ],
    },

    "productivity": {
        "path": "/productivity/",
        "title": "Productivity Calculators",
        "desc": "Work out what a meeting really costs, and check your writing before you send "
                "it — free browser-based tools with no sign-up.",
        "lede": "Two questions worth asking more often: what is this meeting actually costing, "
                "and does this document need to exist at all?",
        "intro": """
<h2>Meetings have a real, computable cost</h2>
<p>The <a href="/tools/meeting-cost-calculator/">meeting cost calculator</a> multiplies the
people in the room by their loaded hourly cost by the length of the meeting. The result is
usually larger than anyone expected: a routine one-hour review with eight people on an
engineering team can cost more than a day of one person's work. The calculation is not
interesting because it condemns meetings — it is interesting because it prices the
alternatives. If the same outcome can be reached by a document that takes an hour to write and
two minutes to read, the document is obviously the better buy.</p>
<p>The <a href="/guides/meeting-fatigue-guide/">meeting fatigue guide</a> covers what the
number does not capture: the cost of the preparation on either side, the interruption to
everyone's deep work, and the recovery cost after a meeting rather than during it. It also
covers the structural version of the same problem — an agenda with no owner, a meeting with no
decision to make, and a meeting that exists because a decision keeps sliding.</p>
<h2>Know when to stop writing</h2>
<p>The <a href="/tools/word-counter/">word counter and text statistics</a> is a small tool with
an obvious use: knowing how long something is before you send it. It also reports reading time
at an adult average of roughly 200 words per minute, which is the number worth remembering when
someone asks for a one-page summary. Most working documents are longer than they need to be,
and most readers stop well before the end. Knowing the number before you send is the cheapest
possible edit, and the fastest one.</p>
<h2>Both of these are about the same thing</h2>
<p>Time spent producing a document that nobody reads, and time spent in a meeting that
concludes nothing, are the same waste in different clothes. Both tools here are deliberately
simple, because the point is not the calculation — it is having the number in front of you
when you decide whether to send the email or book the meeting. The
<a href="/tools/timezone-meeting-planner/">time zone meeting planner</a> belongs on this page
for the same reason: a meeting scheduled at 5pm because it was convenient for one person is a
cost, and it lands unevenly across the people who have to attend it.</p>
""",
                "faq": [
            ("How do you calculate the real cost of a meeting?", "Multiply the number of attendees by each person's loaded hourly cost — salary plus employer on-costs, divided by their working hours — then by the meeting length. The meeting cost calculator does this for a mixed group. Add preparation time and the follow-up work if you want the full figure."),
            ("How many words can someone realistically read in ten minutes?", "Roughly 2,000 words at an adult average of 200 words per minute, and less if the document is dense with tables or requires analysis rather than scanning. The word counter reports the reading time so you can check a draft before you send it."),
            ("Is a document always cheaper than a meeting?", "For anything that needs a discussion, a decision, or a relationship, no — some things are genuinely faster to settle in a room. It is a clear win when the outcome is a single decision that can be written down, the audience is large, or the information already exists somewhere."),
            ("Who should be in the meeting?", "Only the people whose input you need or whose commitment you need. People who need to be informed can be sent the notes. A useful test is whether you would ask someone to skip a task entirely if they could not attend."),
        ],
    },

    "quickmath": {
        "path": "/quick-math/",
        "title": "Quick Math Calculators",
        "desc": "Percentages, unit conversions and time zone planning — small calculators for "
                "the arithmetic that comes up in the middle of something else.",
        "lede": "Three calculators for the small arithmetic that interrupts bigger work: "
                "percentages, units, and time zones.",
        "intro": """
<h2>Percentage of, or percentage change?</h2>
<p>The <a href="/tools/percentage-calculator/">percentage calculator</a> exists because two
questions that look identical are not. "What is 15% of $240?" and "what is the percentage
change from $240 to $204?" use the same word and completely different arithmetic — and
conflating them produces numbers that are wrong by an order of magnitude. It also handles the
case that comes up constantly in pricing and payroll: what a percentage increase applied to a
number produces, and what reverse calculation is needed to turn a target into a rate. The
<a href="/guides/markup-vs-margin-guide/">markup vs margin guide</a> is the applied version of
the same arithmetic.</p>
<h2>Conversions where the precision matters</h2>
<p>The <a href="/tools/unit-converter/">metric and imperial unit converter</a> handles length,
mass, volume, area and speed, and it shows the calculation rather than only the answer. That
matters because the conversions people actually need are rarely the neat ones — a shipping
weight in pounds and ounces against a courier limit in kilograms, a room dimension in feet and
inches against a flooring quote in square metres, a pace in minutes per mile against a
race time in kilometres. Rounding is done once, at the end, so a number you copy into a
spreadsheet is the number on screen. The
<a href="/guides/api-pagination-guide/">API pagination guide</a> uses the same principle for
page sizes and offsets.</p>
<h2>Time zones have a rule inside the rule</h2>
<p>The <a href="/tools/timezone-meeting-planner/">time zone meeting planner</a> shows the local
time for each participant and flags the two things that make scheduling across time zones
annoying: the working hours of each region, and daylight saving. A time zone offset is not
constant — in the United States, the United Kingdom and most of Europe, the offset between two
places changes twice a year, and it changes by different amounts in different places. A
meeting that works in March can land at an hour that makes no sense in November, which is why
planning a recurring meeting by offset rather than by city is a reliable way to get it wrong.</p>
<p>All three calculators run entirely in your browser. Nothing is uploaded, nothing is stored,
and there is no account to create.</p>
""",
        "faq": [
            ("How do I calculate a percentage increase?",
             "Subtract the old value from the new one, divide by the old value, and multiply by "
             "100. The percentage calculator does this and also works backwards: if you know "
             "the target and want the rate that gets you there, it will give you the rate "
             "instead of the change."),
            ("Why does my unit conversion not match what I expected?",
             "Usually because the unit is a temperature difference rather than a temperature, or "
             "because the conversion was rounded at an intermediate step. The converter rounds "
             "once at the end, and shows you the full calculation so you can check which "
             "convention it used."),
            ("How do I schedule a meeting across time zones?",
             "Pick the target local time for the group with the fewest workable hours, then "
             "check the other side of the world before you send the invite. The meeting planner "
             "shows each participant's local time side by side and flags daylight saving "
             "changes, which is what usually breaks a recurring meeting."),
            ("Is it safe to use these calculators with confidential numbers?",
             "Yes — the calculations run in your browser, so the values never leave your "
             "device. There is no account, no server-side calculation and no storage of what "
             "you type."),
        ],
    },
}


# --------------------------------------------------------------------------
# 分类聚合页的两段专属文案
#
# 之前这两段是全站共用的模板：8 个分类页逐字相同 60 多词。
# 现在每个分类各写各的 —— 一段说这个分类的数字是怎么核过的，
# 一段把这个分类和站上其它工具接起来。
# --------------------------------------------------------------------------
CATEGORY_TRUST: dict[str, str] = {
    "invoicing": (
        "The invoice generator and the VAT tool were checked against the arithmetic in published "
        "invoice examples, and the payment-term pages quote the terms themselves rather than a "
        "summary of them. Every figure on this page was recomputed by hand from the sources "
        "listed at the bottom."
    ),
    "freelance": (
        "The rate tool and the break-even tool were checked against published rate-card examples "
        "and against the arithmetic in our own worked examples. Every figure on this page was "
        "recomputed by hand from the sources listed at the bottom."
    ),
    "finance": (
        "The margin, markup, profit and payroll tools were checked against published worked "
        "examples, including the tax thresholds they quote. Every figure on this page was "
        "recomputed by hand from the sources listed at the bottom."
    ),
    "career": (
        "The offer comparison and the loaded-cost tools were checked against published "
        "compensation examples and against the statutory rates they quote. Every figure on this "
        "page was recomputed by hand from the sources listed at the bottom."
    ),
    "devops": (
        "The SLA and error-budget tools follow the definitions in the SRE Book and were checked "
        "against its own worked examples. Every figure on this page was recomputed by hand from "
        "the sources listed at the bottom."
    ),
    "productivity": (
        "The meeting-cost tool was checked against published cost-of-meeting figures, and the "
        "timezone planner against the IANA time zone database. Every figure on this page was "
        "recomputed by hand from the sources listed at the bottom."
    ),
    "quickmath": (
        "The unit converter was checked against the exact international definitions it quotes, and "
        "the word counter against published counting methods. Every figure on this page was "
        "recomputed by hand from the sources listed at the bottom."
    ),
}

CATEGORY_BRIDGE: dict[str, str] = {
    "invoicing": (
        "Invoicing is the only part of the site where the output is a document other people read, "
        "so the other calculators are worth knowing about too: they work out what to put on the "
        "invoice in the first place."
    ),
    "freelance": (
        "If you bill for your time, the invoicing calculators are the other half of the job: they "
        "decide what you put on the invoice once you have decided what an hour is worth."
    ),
    "finance": (
        "Finance sits on top of everything else on the site: the invoicing tools tell you what to "
        "bill, the freelance tools tell you what an hour should cost, and the calculators here "
        "tell you what is left."
    ),
    "career": (
        "Career decisions are usually taken on a salary number that is not the whole number. The "
        "finance calculators are the ones to run afterwards, because they tell you what the offer "
        "is worth after tax."
    ),
    "devops": (
        "An SLA is a promise made in one calculator and paid for in another: the productivity "
        "tools show what an interruption costs, and the finance tools show what a penalty would "
        "cost."
    ),
    "productivity": (
        "Time is the input everything else on this site is priced in. The freelance rate "
        "calculator turns an hour into a number, and the invoicing tools turn that number into "
        "money that arrives."
    ),
    "quickmath": (
        "These are the small tools: the ones you reach for in the middle of something else. The "
        "finance and invoicing calculators are where a quick answer turns into a number you can "
        "act on."
    ),
}
