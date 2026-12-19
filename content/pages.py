"""ToolNest 法律与信息页：关于、联系、隐私政策、条款、免责声明、广告披露。"""

from __future__ import annotations

UPDATED = "November 2026"

LEGAL_PAGES: list[dict] = [
    {
        "slug": "about",
        "nav": "About",
        "title": "About ToolNest",
        "description": "Who publishes ToolNest, how the calculators are built and checked, how the "
                       "site is funded, and the standards every page has to meet.",
        "updated": "December 2026",
        "body": """
<p>ToolNest is a small, independent site of free browser-based calculators for freelancers,
agencies and small teams. Every tool runs entirely as client-side JavaScript: the numbers you
type are processed on your own device and are never transmitted to us, because we have no
backend to receive them.</p>

<h2>Who publishes this site</h2>
<p>Everything on ToolNest is written, checked and published by <strong>{{AUTHOR}}</strong>{{AUTHOR_TITLE_CLAUSE}}
— a one-person editorial operation run by the site's owner. There is no anonymous contributor
pool, no guest-post network and no outsourced content farm. Every article carries the same
byline — {{AUTHOR_DISPLAY}} — and the person behind that byline is reachable at
<a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a>.</p>
<p>We say "one-person" plainly because it matters: it tells you exactly who answers when something
is wrong, and it means there is no editorial layer between the calculation and the reader. It
also means we are small, so we publish when we have something worth publishing rather than on a
schedule.</p>

<h2>Why this exists</h2>
<p>Most "free" calculators send your figures to a server, store them for analytics, and show you
ads on the way back. The arithmetic itself is trivial — it is a division. What is not trivial is
being able to run the calculation in front of a client, on a phone, with no sign-up, no app and
no connection to a company that might one day be acquired and start shipping your data
somewhere else.</p>
<p>The second reason is defensibility. A number you cannot explain is a number you cannot use
when a client pushes back. So every tool on this site shows the formula it used, states its
assumptions, and says where it stops being valid — and every guide behind it works the same
arithmetic out on the page in front of you.</p>

<h2>What we publish</h2>
<ul>
  <li><strong>Calculators</strong> that solve one specific problem — a rate, a margin, an invoice,
  an SLA budget — with the working shown.</li>
  <li><strong>Guides</strong> that explain the reasoning behind those calculators, with worked
  examples and the primary sources attached.</li>
  <li><strong>Comparisons</strong> that put two real options side by side with the numbers on
  both sides, so the trade-off is visible rather than implied.</li>
  <li><strong>Reference pages</strong> — our <a href="/sources/">full source index</a>, our
  <a href="/editorial-policy/">editorial policy</a> and our
  <a href="/how-we-build-tools/">build-and-test process</a> — so you can hold us to a standard
  instead of taking our word for it.</li>
</ul>

<h2>What we do not publish</h2>
<ul>
  <li>Thin aggregation. We do not summarise pages we read into posts that add nothing.</li>
  <li>"Best X" listicles with no original number, no comparison and no decision rule in them.</li>
  <li>Anything we cannot show the working for.</li>
  <li>Calculated estimates presented as facts. Where a figure is an assumption — a tax rate, a
  billable-hours ratio, a typical margin — the page says so and tells you which number to change.</li>
  <li>Content written to a keyword brief rather than to a question someone actually has.</li>
</ul>

<h2>How the site is funded</h2>
<p>ToolNest is funded by advertising. We use Google AdSense, and the ads are clearly separated
from the tools themselves. Advertising never changes a calculation, never appears inside a form
and never interferes with a result. If an ad loads slowly it cannot affect the maths, because the
tool code runs independently of the ad code. We do not sell placements, and we have not accepted
a paid link or a guest post — see our
<a href="/advertising-disclosure/">advertising disclosure</a>.</p>

<h2>How our pages are checked</h2>
<p>Every article goes through the same process: research from primary sources first, a draft that
shows its arithmetic, then a separate pass where each figure is recomputed by hand and checked
against the code of the tool it describes. The sources behind each page are listed at the bottom
of the page and collected in the <a href="/sources/">source index</a>. The full process is set
out in the <a href="/editorial-policy/">editorial policy</a>.</p>

<h2>The code is public</h2>
<p>The entire site — every calculator, every article, and the script that builds both — is
published as open source at <a href="{{GITHUB_URL}}" rel="noopener">{{GITHUB_URL}}</a> under the
MIT licence. You can read the exact formula a tool uses, check the arithmetic yourself, run the
whole site on your own machine, and see the full history of what changed and when. If a number on
this site is wrong, the reason is in the source, not behind it.</p>
<p>This is not a gesture of transparency; it is the point. A calculator you cannot inspect is just
an answer you have to trust, and we are asking you to trust ours for money. Every worked example
published on this site is re-verified against the live tool with a headless browser, and the
verification script is in the repository too — so you can re-run the check and disagree with us in
public if you like.</p>

<h2>Corrections</h2>
<p>If you find a calculation error, <a href="/contact/">tell us</a>. We will fix it and note the
change on the page. Corrections to published guides are made openly, with the date the page was
last updated shown at the top.</p>

<h2>Contact</h2>
<p>Questions, bug reports and tool requests: <a href="/contact/">contact page</a>. Email
<a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a> if you prefer.</p>
""",
    },
    {
        "slug": "contact",
        "nav": "Contact",
        "title": "Contact ToolNest",
        "description": "Get in touch with the ToolNest team — bug reports, tool requests and corrections.",
        "updated": UPDATED,
        "body": """
<p>We read everything, and we answer most messages within a few working days.</p>

<h2>Email</h2>
<p><a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a></p>

<h2>Who you are writing to</h2>
<p>Messages go to <strong>{{AUTHOR}}</strong>{{AUTHOR_TITLE_CLAUSE}}, who is the site's owner and
the editor behind every byline here. There is no support ticket queue and no outsourced
correspondence team — the person who wrote the page is the person who reads the mail about it, so
a specific, reproducible bug report usually gets a real answer.</p>

<h2>What to include</h2>
<ul>
  <li><strong>Bug report:</strong> which tool, what you entered, what you expected and what you
      got. If the result looks wrong, the browser and version help.</li>
  <li><strong>Tool request:</strong> the calculation you keep doing by hand. The more specific
      the request, the more likely it is to get built.</li>
  <li><strong>Correction:</strong> a link to the page and the sentence that should change.</li>
  <li><strong>Advertising or partnership enquiry:</strong> include the publication and the target
      audience.</li>
</ul>

<h2>Privacy</h2>
<p>We do not keep records of anything you type into a tool, because it never leaves your browser.
Messages sent by email are used only to answer you. See the <a href="/privacy/">Privacy
Policy</a> for the full detail.</p>

<h2>Reporting an ad</h2>
<p>Ad content is served by Google and can change without notice. If an ad on this site is
misleading, inappropriate or breaks a claim we make, tell us and we will pass it on to Google and
stop serving ads on the page where it appeared.</p>

<h2>What we can and cannot help with</h2>
<p>We can fix a calculation, correct a figure in an article, explain which assumption a tool made,
and point you at the source behind a number. We cannot give personalised tax, legal, accounting or
investment advice, run calculations for you, or take over a piece of client work. Those are
decisions that depend on your jurisdiction and your situation, and a calculator that pretends
otherwise is worse than no calculator at all.</p>

<h2>Frequently asked</h2>
<ul>
  <li><strong>Can you do the calculation for me and send it back?</strong> No. The point of the
      tools is that the arithmetic happens in your browser and never reaches us.</li>
  <li><strong>Do you offer bulk or batch processing?</strong> No. Each tool handles one
      calculation at a time, on purpose.</li>
  <li><strong>Will you review my freelance contract?</strong> No. We publish general guides, not
      legal reviews of individual documents.</li>
  <li><strong>Do you have an API?</strong> No, and we are not planning one.</li>
  <li><strong>Can I republish your articles?</strong> Only with a link back and a clear statement
      of where the work came from. Ask first and we will usually say yes.</li>
  <li><strong>How quickly do corrections go live?</strong> Calculation errors are fixed within a
      day or two. Text corrections usually go out with the next update pass, which is monthly.</li>
</ul>
""",
    },
    {
        "slug": "privacy",
        "nav": "Privacy Policy",
        "title": "Privacy Policy — ToolNest",
        "description": "How ToolNest handles data, cookies and third-party advertising, including Google AdSense.",
        "updated": "December 2026",
        "body": """
<p><strong>Short version:</strong> the calculators on this site run in your browser and nothing
you type is sent to us. We do use advertising and analytics cookies, set by Google, and this
policy explains what that means.</p>

<h2>1. Who we are</h2>
<p>ToolNest is an independent site operated for the purpose of providing free online calculators
and related guides. For questions about this policy, use the <a href="/contact/">contact page</a>.</p>

<h2>2. Data from the tools</h2>
<p>The calculators are written in JavaScript that runs entirely in your browser. Values you enter
are used for the calculation on your own device and are not transmitted, logged or stored by us.
We have no database that receives your figures and no account system to log into.</p>
<p>Where a tool offers a copy or print function, that action is performed by your browser. If you
choose to share the result, you are sharing it directly with whoever you send it to.</p>

<h2>3. Cookies and advertising</h2>
<p>This site uses Google AdSense to display advertisements.</p>
<ul>
  <li>Third-party vendors, including Google, use cookies to serve ads based on your prior visits
      to this and other websites.</li>
  <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on
      your visit to this and/or other sites on the internet.</li>
  <li>You may opt out of personalised advertising by visiting
      <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google
      Ads Settings</a>.</li>
  <li>You can opt out of third-party vendor cookies for personalised advertising at
      <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>,
      or opt out of a third-party vendor's use of cookies for personalised advertising at
      <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
  <li>For more information on how Google uses data from sites that use its services, see
      <a href="https://policies.google.com/technologies/ads" rel="nofollow noopener" target="_blank">Google
      advertising policies</a> and the
      <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">partner
      sites policy</a>.</li>
</ul>
<p>A "Privacy Choices" link may also appear in the footer of pages that carry advertising, letting
you review and change your personalised advertising preferences.</p>

<h3>How to manage your consent</h3>
<p>Where you live in a region that requires prior consent for personalised advertising, a consent
message appears the first time you open the site, before any advertising cookie is set. That
message has two buttons: <strong>Accept</strong> and <strong>Reject</strong>. Choose either one and
the site remembers your choice for future visits.</p>
<p>Rejecting consent does not disable the tools. The calculators run on your own device either
way — consent governs advertising cookies, not the arithmetic. If you reject and then decide you
want to change your mind, the same consent banner can be reopened from the "Privacy Choices" link
in the footer of any page that carries advertising, and your new answer replaces the old one.</p>
<p>Two things worth separating: declining personalised ads is a browser-side setting that also
applies to other sites you visit, while blocking cookies entirely is a browser or extension
setting that can affect other parts of the web. If you use an extension that blocks third-party
cookies, the advertising slots on this site will simply stay empty — the tools are unaffected.</p>

<h2>4. Analytics</h2>
<p>We may use privacy-conscious, aggregated analytics to understand which tools are useful and which
pages need work. These measurements are designed to avoid identifying you personally: we record
aggregate page view counts and referral sources, not the content you enter into any tool.</p>

<h2>5. Server logs</h2>
<p>Our hosting provider keeps standard technical logs — IP address, user agent, requested URL and
timestamp — for security and troubleshooting. These logs are retained for a short period and are
not combined with any personal information.</p>

<h2>6. External links</h2>
<p>Guides and tool pages may link to other websites. Once you follow such a link, that site's own
privacy policy applies. We are not responsible for the content or practices of third-party
sites.</p>

<h2>7. Children</h2>
<p>This site is not directed at children under 13 and we do not knowingly collect personal
information from them.</p>

<h2>8. Your rights</h2>
<p>If you are in the EEA, the UK, Switzerland or another region with equivalent protection, you have
rights to access, correct, delete or restrict the processing of your personal data, and to object
to processing. Because we do not collect personal data through the tools, most requests concern
advertising cookies, which you can control through the links in section 3 and through Google's
<a href="https://myaccount.google.com/data-and-privacy" rel="nofollow noopener" target="_blank">data
and privacy controls</a>.</p>

<h2>9. Changes</h2>
<p>We will update this page when our practices change, and revise the "last updated" date at the
top. Material changes will be summarised on this page rather than hidden behind a changelog.</p>

<h2>10. Contact</h2>
<p>Questions about this policy: <a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a>.</p>
""",
    },
    {
        "slug": "terms",
        "nav": "Terms of Use",
        "title": "Terms of Use — ToolNest",
        "description": "The terms that apply when you use the ToolNest calculators and guides.",
        "updated": UPDATED,
        "body": """
<p>By using ToolNest you agree to these terms. If you do not agree, please do not use the
site.</p>

<h2>0. Who operates this site</h2>
<p>ToolNest is an independent, one-person publication operated by the site's owner, who is also
the editor and the person behind the byline on every article. There is no anonymous contributor
pool and no third-party content vendor. The operator can be reached at
<a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a>, and the editorial standards this
site works to are published on our <a href="/editorial-policy/">editorial policy</a> and
<a href="/how-we-build-tools/">how we build tools</a> pages. If a term in this document conflicts
with those published standards, the standards describe what we actually do and we intend to keep
the two aligned.</p>

<h2>1. Use of the tools</h2>
<p>The calculators are provided free of charge for personal and commercial use. You may use the
results in your own work. You may not present the output of a tool as a substitute for professional
advice — financial, legal, tax or otherwise.</p>

<h2>2. No warranty</h2>
<p>The tools are provided "as is", without warranty of any kind, express or implied. The results
depend entirely on the accuracy of the values you enter and on the assumptions each tool
documents. We are not liable for any loss arising from the use of, or reliance on, this site.</p>

<h2>3. Acceptable use</h2>
<ul>
  <li>Do not attempt to disrupt the service, scrape it at a rate that degrades it for others, or
      attempt to gain unauthorised access to any system.</li>
  <li>Do not use the site to distribute malware or unlawful material.</li>
  <li>Automated access that is respectful of the site and does not interfere with other visitors
      is generally acceptable; contact us first if you plan to build something on top of it.</li>
</ul>

<h2>4. Advertising</h2>
<p>The site displays third-party advertising. We do not endorse advertised products or services
and we are not responsible for the content of advertisements or for transactions you enter into
with an advertiser. Ads are labelled clearly as advertising.</p>

<h2>5. Intellectual property</h2>
<p>The site design, written content and tool code are our property unless otherwise stated. You
may quote short extracts with a link back to the source page.</p>

<h2>6. Limitation of liability</h2>
<p>To the maximum extent permitted by law, we are not liable for any indirect or consequential
loss arising from use of this site, including lost profit, lost data or business interruption.</p>

<h2>7. Governing law</h2>
<p>These terms are governed by the laws of the jurisdiction in which the operator of this site is
established, without regard to conflict-of-law rules, and the courts of that jurisdiction have
jurisdiction over any dispute, without prejudice to mandatory consumer protection rights in your
country of residence.</p>
<p>Where you deal with us as a consumer, nothing in this section removes the protection you have
under the mandatory consumer law of your country of residence. If a provision of these terms is
unenforceable where you live, it is unenforceable against you and the rest of these terms still
apply.</p>

<h2>8. Contact</h2>
<p>Questions about these terms: <a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a>.</p>
""",
    },
    {
        "slug": "disclaimer",
        "nav": "Disclaimer",
        "title": "Disclaimer — ToolNest",
        "description": "Accuracy, professional advice and external link disclaimers for ToolNest.",
        "updated": UPDATED,
        "body": """
<h2>Professional advice</h2>
<p>Nothing on this site is financial, legal, tax, accounting or employment advice. The
calculators generalise; real decisions depend on facts we know nothing about. If a number here
matters to a decision worth money, check it against your own records or a qualified professional.</p>

<h2>Accuracy</h2>
<p>We test every formula and show the working on the tool page. Even so, rounding, unit
assumptions and differences in local rules can produce results that do not match your situation.
Tax rates, contribution thresholds and payroll costs vary by country and change over time — the
assumptions are stated on each page so you can correct them.</p>

<h2>What the calculators do and do not know</h2>
<p>Each calculator does one thing, with the inputs you give it. It does not know your contract,
your tax bracket, your jurisdiction, your employment status or what happened last quarter.
Several calculators rest on an assumption that is broadly true but not universally true - for
example, that an overtime threshold applies to every employee you are modelling - and that
assumption is stated on the page so you can overrule it. Where a result depends heavily on one
input, the tool shows you which one and why.</p>

<h2>External links</h2>
<p>We link to third-party sites we consider useful. We do not control them and we are not
responsible for their content, accuracy or practices. A link is not an endorsement.</p>
<p>Where we cite a primary source - a tax authority, a statute, a published standard - the link
goes to the source itself rather than to a summary of it. Those links are there so you can check
us, and they are dated: a page can be correct when it is written and out of date when the rule
behind it moves.</p>

<h2>Advertising</h2>
<p>Ads are served by third parties and may link to sites we have no relationship with. Treat
advertised claims with the same care you would apply to any sales pitch, and check the domain
before entering personal or financial information.</p>

<h2>Rounding</h2>
<p>Results are rounded for display, not for calculation. The working uses full precision, so a
figure shown to two decimal places is the display of a more exact number. If you are copying a
result into a spreadsheet, use the more precise figure if the tool shows one, and expect small
differences if you re-derive it by hand from rounded inputs.</p>

<h2>Jurisdiction</h2>
<p>ToolNest is not local counsel in any jurisdiction. The examples are written for a reader in
the United Kingdom, the United States and the European Union, and they reflect the rules in
force at the time of writing. If your situation is governed by rules we have not covered, treat
the output as arithmetic rather than as an answer about what the law requires.</p>

<h2>Availability</h2>
<p>We aim to keep the tools available and accurate but do not guarantee uninterrupted access.
Tool results are recalculated live in your browser, so a temporary outage affects availability
only, not your data.</p>

<h2>If you think we have got something wrong</h2>
<p>Tell us. Every page carries a review date precisely so that an error can be found and dated
rather than argued about. If a calculator gives you a wrong answer, send the inputs and the result
you expected through our <a href="/contact/">contact page</a> and we will reproduce it, fix it if
it is ours, and update the review date when we have.</p>
""",
    },
    {
        "slug": "advertising-disclosure",
        "nav": "Advertising Disclosure",
        "title": "Advertising Disclosure — ToolNest",
        "description": "How ToolNest makes money, how ads are labelled, and how to report a bad ad.",
        "updated": UPDATED,
        "body": """
<h2>How ToolNest is funded</h2>
<p>ToolNest is free. It is funded by advertising served by Google AdSense. We do not charge for
the calculators, do not sell your data, and do not take payment for favourable placement in the
guides.</p>

<h2>How ads are handled</h2>
<ul>
  <li>Ads appear outside the interactive area of every tool. They never appear inside a form, next
      to a result, or in a position that could be mistaken for part of a calculation.</li>
  <li>Advertising never changes any calculation or any written recommendation.</li>
  <li>Ad content is selected by Google, not by us, and can change without notice.</li>
</ul>

<h2>Personalised advertising and cookies</h2>
<p>Google may use cookies and similar technologies to serve ads based on your prior visits to this
site and to other sites. Where the law requires consent before personalised advertising, we ask
for it through the consent message configured in Google's Funding Choices tool, and we honour the
choice you make there.</p>
<p>The calculators themselves do not use cookies, do not store what you type, and do not send
anything you enter to us or to anyone else. Every calculation happens in your own browser. If you
clear your cookies, the only thing you lose is the ad preferences Google stored for you - not a
single number you have calculated.</p>
<p>You can change how ads are personalised in Google's
<a href="https://adssettings.google.com/" target="_blank" rel="nofollow noopener">Ads Settings</a>,
and you can opt out of third-party vendor cookies through
<a href="https://www.aboutads.info/choices/" target="_blank" rel="nofollow noopener">aboutads.info</a>.
This site sets no advertising cookie of its own.</p>

<h2>How ads are labelled</h2>
<p>Display ads carry Google's own "Ad" or "Sponsored" label, and links inside ad units are marked
as advertised. That labelling is applied by Google, not by us - which is exactly why we tell you
to read the domain before you follow one. An advertisement can look like an ordinary link, and a
paid placement is not the same as something we have checked.</p>

<h2>Affiliate and sponsored content</h2>
<p>At some point we may link to products we use ourselves. If we ever do, that link will be marked
as a sponsored or affiliate link, and the recommendation will be about tools we actually use — the
calculators on this site are free and stay free regardless.</p>
<p>We will not accept payment to write a comparison, to change a rating, or to move a tool up a
list. There is no rating on this site that anyone can buy.</p>

<h2>Reporting a problem</h2>
<p>If an ad is misleading, inappropriate or breaks a claim made on this site, please
<a href="/contact/">report it</a>. We will raise it with Google and disable advertising on the
affected page.</p>
""",
    },
    {
        "slug": "editorial-policy",
        "nav": "Editorial Policy",
        "title": "Editorial Policy — ToolNest",
        "description": "How a ToolNest article is researched, written, checked and corrected — "
                       "and what we refuse to publish.",
        "updated": "December 2026",
        "body": """
<p>This page describes exactly how a page on this site gets made, what we check before it goes
out, and what we do when it turns out to be wrong. It is written to be checked against, not to be
read once and forgotten.</p>

<h2>Who writes here</h2>
<p>Everything is written, checked and published by <strong>{{AUTHOR}}</strong>{{AUTHOR_TITLE_CLAUSE}},
a one-person operation run by the site's owner. There is no anonymous contributor pool, no
guest-post network and no outsourced writing. That means a page's byline names a real accountable
desk, and an email to <a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a> reaches the
person who wrote it.</p>

<h2>How an article is produced</h2>
<ol>
  <li><strong>Pick a question someone actually asked.</strong> The starting point is a real
      calculation problem, not a keyword. If we cannot state the question in one sentence, the
      article does not get written.</li>
  <li><strong>Research first, from primary sources.</strong> Official tax authorities, standards
      bodies and government statistics come first. We do not cite an article that merely repeats
      another article. Where a figure cannot be traced to a primary source, the page labels it an
      assumption and says which number to change.</li>
  <li><strong>Derive before asserting.</strong> Where the topic involves arithmetic — rates,
      margins, error budgets, overtime — the article works the problem out on the page. The
      formula is written out, not described in prose.</li>
  <li><strong>Work every example by hand.</strong> At least one worked example per article is
      recomputed from scratch, and every example that touches a boundary (zero, negative, a
      rounding threshold, a statutory limit) is checked on purpose, not by accident.</li>
  <li><strong>Match the tool, if there is one.</strong> When an article describes a calculator on
      this site, the described inputs, units, rounding and limits are checked against the code
      that runs in your browser. A guide that does not match its own tool is a bug.</li>
  <li><strong>Second pass for errors.</strong> Before publishing, the article gets a separate
      read that looks only for arithmetic slips, broken logic and unsupported claims.</li>
</ol>

<h2>What "fact-checked" means here</h2>
<p>It means the numbers were recomputed and the cited sources were opened and read. It does not
mean the page is legal, tax or financial advice, and it does not mean the position of an
authority cannot change. Rules about tax, employment and invoicing differ by jurisdiction and
change over time; where a page touches one, it says so and points you at the authoritative
source for your country.</p>

<h2>Sources</h2>
<p>Every long article ends with a <strong>Sources</strong> list, and those links are collected in
the <a href="/sources/">full source index</a>. We link to the authority itself — the statute, the
agency, the standards document — rather than to a summary of it. Where we could not find a
primary source, the figure appears as a stated assumption instead of a citation.</p>
<p>The pages themselves are built from a public source repository at
<a href="{{GITHUB_URL}}" rel="noopener">{{GITHUB_URL}}</a>. The text you are reading, the
calculator it describes and the script that puts them online are all there, with the complete
commit history — so a claim can be traced back to the exact revision that made it.</p>

<h2>Corrections</h2>
<p>If you find an error, <a href="/contact/">tell us</a>. We will fix it and note the change on
the page. We do not quietly rewrite a published number: a materially changed figure gets a note
saying what changed, and the page's updated date moves. If a page has been corrected, the
correction is visible on the page rather than buried in a changelog nobody reads.</p>

<h2>What we will not publish</h2>
<ul>
  <li>Thin aggregation — summaries that add nothing to the source.</li>
  <li>"Best X" lists with no original number, no comparison and no decision rule in them.</li>
  <li>Content written to a keyword brief instead of to a question.</li>
  <li>Paywalled, undisclosed sponsored posts. We do not sell placements and we do not accept
      guest posts.</li>
  <li>Anything we cannot show the working for.</li>
</ul>

<h2>Advertising and independence</h2>
<p>ToolNest is funded by Google AdSense. Advertisers do not see the article before it is
published, do not get to review it afterwards, and have no say over which tools exist or what
they say. Ads never appear inside a tool form, never sit next to a result, and never change a
calculation. See the <a href="/advertising-disclosure/">advertising disclosure</a>.</p>

<h2>Generative tools</h2>
<p>We use language and code assistants to help with drafting, with checking arithmetic and with
tooling. Every published figure is verified by a human against the cited source and against the
code that ships to the browser; every published page has been read by a person before it went
out. We do not publish generated text that nobody has checked, and we do not use generative tools
to fabricate sources, statistics or quotations.</p>

<h2>Corrections contact</h2>
<p>Corrections and questions about this policy: <a href="/contact/">contact page</a> or
<a href="mailto:hello@toolsnest.site">hello@toolsnest.site</a>.</p>
""",
    },
    {
        "slug": "how-we-build-tools",
        "nav": "How We Build Tools",
        "title": "How We Build and Test the ToolNest Calculators",
        "description": "The build, testing, rounding and accuracy rules every ToolNest calculator "
                       "follows — and how to report a wrong result.",
        "updated": "December 2026",
        "body": """
<p>Every calculator on this site is a single JavaScript file that runs in your browser. There is
no server, no account and no database. That is not a gimmick: it is the reason your figures never
leave your device, and it is also the reason the whole site stays fast and stays up.</p>

<h2>How a tool is built</h2>
<ol>
  <li><strong>Write the formula first.</strong> Before any interface exists, the calculation is
      written out in plain notation, with its inputs, its assumptions and its rounding defined.
      If the formula cannot be written out, it is not ready to be coded.</li>
  <li><strong>Read the source.</strong> Where the formula comes from a standard, a statute or an
      official guide, that source is recorded and published on the tool's
      <a href="/sources/">source index</a> page.</li>
  <li><strong>Code it plainly.</strong> Each tool is one file with no build step, no framework and
      no third-party dependency, so there is no hidden layer between the number you see and the
      arithmetic that produced it.</li>
  <li><strong>Show the working.</strong> Every tool page explains the formula in words, lists the
      assumptions, states the units, and says what it does not cover.</li>
</ol>

<h2>How a tool is tested</h2>
<p>Each calculator gets a test pass before it ships and a re-test whenever it changes. The pass
covers four things:</p>
<ul>
  <li><strong>Known-good examples.</strong> Each worked example published on the tool page is
      recomputed by hand and then run through the code. If the code and the page disagree, the
      page is wrong until proven otherwise.</li>
  <li><strong>Edge cases.</strong> Zero, negative, very large and very small inputs, empty
      fields, non-numeric text, and the rounding threshold itself. A calculator that produces
      "NaN" or "Infinity" on the page is treated as a bug, not a cosmetic issue.</li>
  <li><strong>Unit and direction checks.</strong> Percentages that could be read as a fraction or
      a percent, currency amounts that could be read as minor units, and rates that could be read
      as hourly or annual. The interface states the unit on the field itself so the ambiguity
      cannot survive.</li>
  <li><strong>Rounding and formatting.</strong> Results are rounded at a defined place, once, at
      the end of the calculation — not at each intermediate step, which is how rounding errors
      creep in.</li>
</ul>

<h2>Rounding, precision and units</h2>
<p>Intermediate values are kept at full floating-point precision and rounding is applied once, at
the point where the number is displayed. Displayed money is rounded to two decimal places,
percentages to two, and ratios and counts to whole numbers. Where a tool's output depends on a
rate that changes — tax bands, contribution thresholds, overtime multipliers — the rate is an
explicit, editable field rather than a constant buried in the code, and the page tells you to
check it against your own jurisdiction.</p>

<h2>What the tools deliberately do not do</h2>
<p>Each calculator has a stated scope. Typical exclusions: no multi-currency conversion, no
handling of mid-period rate changes, no rounding to a statutory filing basis, no interpretation
of tax law, and no live market data. Where a tool would need one of those to be accurate, we
would rather say so on the page than let a wrong number travel.</p>

<h2>How we fix a wrong result</h2>
<p>If a calculator gives you a wrong answer, <a href="/contact/">tell us</a> with the inputs you
used and the result you got. We will reproduce it, fix it if it is a bug, and correct the page
if the documentation was the thing that was wrong. Bugs in the calculation are fixed as bugs;
they are not quietly adjusted to match a worked example.</p>

<h2>Where the code lives</h2>
<p>Every tool, every article and the build script that produces them are published as open source
at <a href="{{GITHUB_URL}}" rel="noopener">{{GITHUB_URL}}</a> under the MIT licence. That
repository contains the full history of the site, so you can see when a formula changed, read the
diff that changed it, and run the build yourself.</p>
<p>The verification described above is automated, not just promised. Each of the worked examples
published across this site is checked against the live calculator in a headless browser and the
results compared field by field; the script that does it is in the same repository, and every
change to a tool has to keep that check green. If a calculation is wrong, it is a failing test
rather than a surprise you find yourself.</p>

<h2>Why it is all client-side</h2>
<p>Running in the browser means no data leaves your device, the tools work offline once the page
has loaded, there is no account to create, and there is no ad script on the critical path of the
calculation. It also means we cannot see what you typed — which is a feature, and which is why
we cannot offer accounts or save your results.</p>
""",
    },
]
