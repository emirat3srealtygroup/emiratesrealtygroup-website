#!/usr/bin/env python3
"""Builds the Emirates Realty Group pages from one shared template. Run: python3 build.py"""
import os
D = os.path.dirname(os.path.abspath(__file__))
SITE = "Emirates Realty Group"
WA = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.4.7 4.7 1.9 6.7L3 29l6.9-2.1c1.9 1 4 1.6 6.1 1.6 7 0 12.7-5.7 12.7-12.7S23 3 16 3zm7.4 17.9c-.3.9-1.8 1.7-2.5 1.8-.7.1-1.5.2-4.6-1-3.9-1.6-6.4-5.5-6.6-5.8-.2-.3-1.6-2.1-1.6-4s1-2.8 1.3-3.2c.3-.4.7-.5 1-.5h.7c.2 0 .5 0 .8.6.3.7 1 2.4 1.1 2.6.1.2.1.4 0 .6-.1.2-.2.4-.4.6l-.6.7c-.2.2-.4.4-.2.8.2.4 1 1.6 2.1 2.6 1.4 1.3 2.6 1.7 3 1.9.4.2.6.2.8-.1.2-.3 1-1.1 1.2-1.5.3-.4.5-.3.9-.2.4.1 2.3 1.1 2.7 1.3.4.2.7.3.8.5.1.1.1.9-.2 1.8z"/></svg>'

BAND = f'''<section class="band" id="project-check"><div class="wrap"><div class="grid g2" style="align-items:center;gap:48px">
 <div><div class="kicker">Free project check</div><h2>Send us the project. <span class="hl">We'll break it down.</span></h2>
 <p>The real cost, the payment plan, the escrow and developer checks, and what it could earn you. Before you pay anything.</p>
 <ul class="check-list"><li>True cost and cash needed</li><li>Escrow, developer and broker checks</li><li>Net yield with real service charges</li><li>A shortlist that fits your goal</li></ul>
 <a class="btn btn-wa" data-wa-link="general" href="#">{WA} Prefer WhatsApp? Chat now</a></div>
 <div data-lead-form="project-check" data-title="Check my project" data-button="Check my project"></div>
</div></div></section>
'''

GUIDE_CSS = '<style>@media print{.site-header,.site-footer,.wa-float,.mbar,.no-print{display:none!important}body{background:#fff;font-size:12pt}section{padding:20px 0}.guide-doc{border:0!important;box-shadow:none!important}}.guide-doc{background:#fff;border:1px solid var(--line);border-top:12px solid var(--black);border-radius:12px;padding:40px;max-width:900px;margin:0 auto}.guide-doc table{width:100%;border-collapse:collapse;margin:12px 0 20px}.guide-doc td,.guide-doc th{border-bottom:1px solid var(--grey);padding:10px 8px;text-align:left}.guide-doc th{background:var(--black);color:#fff;font-weight:600}.guide-doc td,.guide-doc th{overflow-wrap:anywhere}@media(max-width:640px){.guide-doc{padding:22px}}</style>'

def page(fname, title, desc, body_attr, main, tail='', extra_head='', og_img='https://emiratesrealtygroup.com/assets/img/og-image.jpg'):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0E0B0A">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_img}">
<meta property="og:url" content="https://emiratesrealtygroup.com/{"" if fname=="index.html" else fname}">
<link rel="canonical" href="https://emiratesrealtygroup.com/{"" if fname=="index.html" else fname}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/outfit-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<link rel="stylesheet" href="assets/css/editorial.css">
<link rel="stylesheet" href="assets/css/cinema.css">{extra_head}
</head>
<body {body_attr}>
<header id="site-header" class="site-header"></header>
<main>
{main.replace('[[BAND]]', BAND)}
</main>
<footer id="site-footer" class="site-footer"></footer>
<script src="assets/js/site.js"></script>
<script src="assets/js/content.js"></script>
<script src="assets/js/tools.js"></script>
{tail}
</body>
</html>
'''
    open(os.path.join(D, fname), 'w').write(html)
    print('wrote', fname)

T = lambda s: f'{s} | {SITE}'

# ---------------- index ----------------
page('index.html', 'Emirates Realty Group | UAE property, explained for buyers and investors',
 'Dubai property, explained floor by floor. The real numbers, laws and checks behind UAE property: true-cost calculator, payment plans, escrow, net yield and Golden Visa.',
 'data-wa="general" class="ed-home"', f'''
<section class="ed-hero cin-hero">
 <img class="ed-hero-img" src="assets/img/ed/hero.jpg" alt="Dubai skyline at night" fetchpriority="high">
 <div class="cin-tint"></div><div class="cin-vig"></div>
 <div class="wrap cin-mid">
  <p class="cin-ey">Emirates Realty Group · Dubai</p>
  <h1>Dubai property,<b>floor by floor.</b></h1>
  <p class="cin-sub">The real numbers, laws and checks behind every UAE property deal, explained before you sign.</p>
  <div class="btns cin-btns"><a class="btn cin-btn" href="#true-cost">What will it really cost?</a><a class="btn cin-ghost" href="guides.html">Free investor kit</a></div>
 </div>
 <div class="wrap cin-chips">
  <a href="#real-price"><b>+7.5%</b><span>Real fees on top</span></a>
  <a href="#escrow-intro"><b>100%</b><span>Off-plan in escrow</span></a>
  <a href="#rental-yield"><b>5.2%</b><span>Net, not gross</span></a>
  <a href="#golden-visa"><b>10 yrs</b><span>Golden Visa</span></a>
 </div>
 <nav class="wrap cin-chap" aria-label="Chapters"><a class="on" href="#real-price">01 The real price</a><a href="#escrow-intro">02 Escrow</a><a href="#plans">03 Payment plans</a><a href="#safety">04 Safety check</a><a href="#yield">05 Net yield</a><a href="#golden-visa">06 Golden Visa</a></nav>
</section>

<section id="intro"><div class="wrap">
 <div class="ed-intro rv">
  <div class="kicker">The idea</div>
  <p class="ed-statement">A listing price is where your budget <b>starts</b>, not where it ends. We take every deal apart, floor by floor: the fees, the escrow, the payments and the yield, so you see the <b>whole building</b> before you buy.</p>
 </div>
 <div class="ed-nums rv">
  <div><b>4<i>%</i></b><span>Dubai Land Department transfer fee</span></div>
  <div><b>2007</b><span>Off-plan escrow law in force since</span></div>
  <div><b>5<i>%</i></b><span>Typically retained for a year after completion</span></div>
  <div><b>10<i>yrs</i></b><span>Golden Visa from AED 2M in property</span></div>
 </div>
</div></section>

<section class="white" id="real-price"><div class="wrap ed-chapter">
 <div class="ed-side rv"><span class="ed-no">01</span><div class="kicker">The real price</div><h2>The price is where <span class="hl">your budget starts.</span></h2>
 <p>An AED 2M resale apartment bought with a mortgage costs roughly <b class="hl">7–8% more in fees</b>, and your mortgage won't cover any of it. Move the sliders to see your own numbers.</p></div>
 <div data-tool="true-cost" id="true-cost" class="rv"></div>
</div></section>

<section class="ed-break" id="escrow-intro">
 <img src="assets/img/ed/downtown.jpg" alt="Downtown Dubai towers around the fountain lake" loading="lazy">
 <div class="wrap rv"><div class="kicker">02 — Off-plan, explained</div>
 <h2>In Dubai, your off-plan money is <span class="hl">locked by law.</span></h2>
 <p>Since 2007, every off-plan project in Dubai has had to keep buyers' money in its own escrow account at an approved bank. Here's what happens to every dirham you pay.</p></div>
 <span class="ed-cap">Downtown Dubai</span>
</section>

<section id="escrow"><div class="wrap">
 <ol class="ed-list">{"".join(f'<li class="rv"><h3>{h}</h3><p>{p}</p><small>{r}</small></li>' for h,p,r in [
  ("You pay into escrow, not the developer.","Every instalment goes into the project's own escrow account at an approved bank, reported to the Land Department.","Dubai escrow law"),
  ("One project. One account.","A developer building five towers needs five escrow accounts. Your money can only build your project, never another tower.","One account per project"),
  ("Creditors can't touch it.","If the developer owes money elsewhere, those creditors can't seize the payments sitting in your project's escrow account.","Ring-fenced funds"),
  ("Released as the building rises.","Money is paid out in stages against construction progress, checked by independent engineers before each release.","Approved by RERA"),
  ("A retention is held back.","Even after completion, part of the account (typically 5%) is retained for a year after the units are registered to buyers.","Defects cover"),
  ("If it stalls: finished or refunded.","If a project is not completed, the escrow bank and the Land Department step in to complete it or refund buyers. Misusing escrow funds is a criminal offence.","Buyer protection")])}</ol>
 <div class="ed-do rv">
  <div><span>Safe sign</span><h3>Registered, owns the land, escrow first</h3><p>A developer must be licensed, open the escrow account against the land's title deed, and get approval before advertising off-plan units.</p></div>
  <div><span>Your job</span><h3>Pay only into the escrow account</h3><p>Escrow only protects money that actually goes into it. Never pay cash, a personal account or a general company account.</p></div>
  <div><span>5-minute check</span><h3>Look the project up on Dubai REST</h3><p>The Land Department's official app shows the project, the developer, completion progress and escrow details.</p></div>
 </div>
 <div class="btns rv" style="margin-top:40px;gap:28px;align-items:center"><a class="btn btn-brand" href="guides.html">Get the off-plan safety checklist</a><a class="ed-link" href="#safety-check">Run the check now →</a><a class="ed-link" href="projects.html?min=2000000">Browse AED 2M+ projects →</a></div>
</div></section>

<section class="white" id="plans"><div class="wrap ed-chapter">
 <div class="ed-side rv"><span class="ed-no">03</span><div class="kicker">Payment plans</div><h2>See <span class="hl">every payment</span> before you book.</h2>
 <p>Pick a plan shape and watch what leaves your account at booking, during construction and at handover.</p></div>
 <div data-tool="payment-plan" id="payment-plan" class="rv"></div>
</div></section>

<section id="safety"><div class="wrap ed-chapter">
 <div class="ed-side rv"><span class="ed-no">04</span><div class="kicker">Safety check</div><h2>Is your project <span class="hl">safe to pay?</span></h2>
 <p>Tick what you've confirmed. Anything left open is a question to ask before you transfer a dirham.</p></div>
 <div data-tool="safety-check" id="safety-check" class="rv"></div>
</div></section>

<section class="white" id="yield"><div class="wrap ed-chapter">
 <div class="ed-side rv"><span class="ed-no">05</span><div class="kicker">Net yield</div><h2>Gross yield sells. <span class="hl">Net yield pays.</span></h2>
 <p>Service charges, empty weeks and management come off the headline number. See what's left.</p></div>
 <div data-tool="rental-yield" id="rental-yield" class="rv"></div>
</div></section>

<section class="ed-split" id="golden-visa">
 <figure><img src="assets/img/ed/tower.jpg" alt="Dubai Marina towers at dusk" loading="lazy"></figure>
 <div class="ed-panel rv"><div class="kicker">06 — Golden Visa</div>
  <h2>Invest. Get a <span class="hl">10-year visa.</span></h2>
  <p>Property worth at least AED 2 million can make you eligible for the UAE's 10-year, renewable Golden Visa. Mortgaged and off-plan property can count, with conditions.</p>
  <div class="ed-figs"><div><b>AED 2M+</b><span>Property value</span></div><div><b>10 yrs</b><span>Renewable residence</span></div></div>
  <div class="btns" style="gap:28px;align-items:center"><a class="btn btn-brand" href="golden-visa.html">How the Golden Visa works</a><a class="ed-link" style="color:#fff" href="projects.html?min=2000000">Visa-eligible projects →</a></div>
 </div>
</section>

<section><div class="wrap">
 <div class="ed-two" style="margin-bottom:56px;align-items:end"><div class="kicker rv">07 — Featured projects</div><div class="rv"><h2>New launches, <span class="hl">made clear.</span></h2><p style="color:var(--muted);font-weight:300;font-size:1.15rem;margin:0">Starting prices, payment plans and handover dates for the latest off-plan projects across the UAE.</p></div></div>
 <div class="ed-rail" id="featured"></div>
 <div class="btns" style="margin-top:36px"><a class="btn btn-line" href="projects.html">See all projects</a></div>
</div></section>

<section class="white"><div class="wrap ed-chapter">
 <div class="ed-side rv"><span class="ed-no">08</span><div class="kicker">Investor match</div><h2>What kind of <span class="hl">investor</span> are you?</h2>
 <p>A few quick questions. We'll point you to the strategy, and the guides, that fit.</p></div>
 <div data-tool="investor-match" id="investor-match" class="rv"></div>
</div></section>

<section><div class="wrap ed-two">
 <div class="rv"><div class="kicker">09 — Free guides</div><h2>The investor kit. <span class="hl">Free.</span></h2></div>
 <div class="grid rv" id="guides" style="gap:0"></div>
</div></section>

<section class="white"><div class="wrap">
 <div class="ed-two" style="margin-bottom:40px"><div class="kicker rv">10 — Glossary</div><h2 class="rv">Speak <span class="hl">UAE property.</span></h2></div>
 <div class="gloss rv" id="gloss"></div>
 <div class="btns" style="margin-top:32px"><a class="ed-link" href="faq.html#glossary">Full glossary →</a></div>
</div></section>

<section><div class="wrap ed-two">
 <div class="rv"><div class="kicker">11 — FAQ</div><h2>Questions investors <span class="hl">actually ask.</span></h2><a class="ed-link" href="faq.html" style="margin-top:20px">All questions →</a></div>
 <div id="faq" class="rv"></div>
</div></section>
[[BAND]]''', '''<script>
SV.ready.then(function(){
  SV.projects().then(function(l){ document.getElementById('featured').innerHTML = l.filter(function(p){return p.featured;}).slice(0,6).map(SV.projectCard).join(''); });
  SV.renderGuides(document.getElementById('guides'), 2);
  SV.renderGlossary(document.getElementById('gloss'), 9);
  SV.renderFAQ(document.getElementById('faq'), 5);
});
</script>''')

# ---------------- guides ----------------
page('guides.html', T('Free UAE Property Investor Guides'), 'Free guides for UAE property investors: the full cost of buying, off-plan safety and escrow, and the Golden Visa through property.', 'data-wa="general"', '''
<section class="page-hero"><div class="wrap">
 <div class="crumb">FREE GUIDES · PDF</div>
 <h1>The investor kit. <span class="hl">Free.</span></h1>
 <p>Practical guides to buying property in the UAE, written for investors. Leave your details once and open any guide; we'll also send it on WhatsApp.</p>
</div></section>
<section style="padding-top:10px"><div class="wrap"><div class="grid" id="guides" style="gap:18px"></div>
<p class="note" style="margin-top:20px">New guides are added regularly. Want one on a specific topic? <a href="#" data-wa-link="general">Tell us on WhatsApp</a>.</p></div></section>
[[BAND]]''', "<script>SV.ready.then(function(){ SV.renderGuides(document.getElementById('guides')); });</script>")

# ---------------- faq ----------------
page('faq.html', T('UAE Property FAQ for Investors'), 'Straight answers for UAE property investors: foreign ownership, fees, off-plan safety, mortgages, rental yield and the Golden Visa.', 'data-wa="general"', f'''
<section class="page-hero"><div class="wrap">
 <div class="crumb">FAQ · STRAIGHT ANSWERS</div>
 <h1>Questions investors <span class="hl">actually ask.</span></h1>
 <p>Straight answers on buying, off-plan, finance and residency in the UAE. Can't find yours? Ask us on WhatsApp.</p>
 <div class="btns"><a class="btn btn-wa" data-wa-link="general" href="#">{WA} Ask your question</a></div>
</div></section>
<section style="padding-top:10px"><div class="wrap"><div id="faq"></div></div></section>
<section class="white" id="glossary"><div class="wrap"><div class="section-head"><div class="kicker">Glossary</div><h2>Speak <span class="hl">UAE property.</span></h2><p>The terms you'll hear from developers, brokers and banks.</p></div><div class="gloss" id="gloss"></div></div></section>
[[BAND]]''', "<script>SV.ready.then(function(){ SV.renderFAQ(document.getElementById('faq')); SV.renderGlossary(document.getElementById('gloss')); });</script>")

# ---------------- tools ----------------
page('tools.html', T('Free UAE Property Investor Tools'), 'Free calculators for UAE property investors: true cost, off-plan payment plans, rental yield, mortgage, off-plan growth, safety check and Golden Visa eligibility.', 'data-wa="general"', '''
<section class="page-hero"><div class="wrap">
 <div class="crumb">TOOLS · FREE · NO SIGN-UP</div>
 <h1>Investor tools, <span class="hl">free.</span></h1>
 <p>Run the numbers before you talk to anyone: true cost, payment plans, rental yield, mortgage, off-plan growth, safety and Golden Visa. Every result can be sent to you, or checked by an advisor on WhatsApp.</p>
</div></section>
<section style="padding-top:10px"><div class="wrap">
 <nav class="tool-index" id="tool-index" aria-label="Tools"></nav>
 <div id="tools"></div>
</div></section>
[[BAND]]''', '''<script>
SV.ready.then(function(){ SV.getJSON('data/tools.json').then(function(list){
  list=list.filter(function(t){return t.show!==false && SV.TOOLS[t.id]});
  document.getElementById('tool-index').innerHTML=list.map(function(t){return '<a href="#'+t.id+'">'+SV.esc(t.menu||SV.TOOLS[t.id].title)+'</a>'}).join('');
  var box=document.getElementById('tools');
  list.forEach(function(t){ var d=document.createElement('div'); d.id=t.id; box.appendChild(d); SV.renderTool(d,t.id,t); });
  if(location.hash){ var el=document.querySelector(location.hash); if(el) setTimeout(function(){el.scrollIntoView()},50); }
});});
</script>''')

# ---------------- golden visa ----------------
page('golden-visa.html', T('UAE Golden Visa Through Property (AED 2M+)'), 'How the UAE 10-year Golden Visa works for property investors: AED 2M threshold, off-plan and mortgaged property, documents, steps and visa-eligible projects.', 'data-wa="goldenVisa"', f'''
<section class="page-hero"><div class="wrap hero-grid">
 <div><div class="crumb">GOLDEN VISA · PROPERTY INVESTOR ROUTE</div>
 <h1>Invest. Get a <span class="hl">10-year visa.</span></h1>
 <p>Property worth at least AED 2 million can make you eligible for the UAE's 10-year, renewable Golden Visa, for you and your family. Here's how it works, what counts and how to apply.</p>
 <div class="btns"><a class="btn btn-brand" href="#gv-check">Check your property →</a><a class="btn btn-wa" data-wa-link="goldenVisa" href="#">{WA} Ask about the visa</a></div></div>
 <div class="visa-card"><div class="note" style="color:#bbb;letter-spacing:.14em">UNITED ARAB EMIRATES · RESIDENCE</div><div class="chip"></div><h3>Golden Visa</h3><p style="margin:0">Property investor route</p><p style="margin:14px 0 4px;letter-spacing:.1em">VALID 10 YEARS · RENEWABLE</p><b>AED 2M+</b><p class="note" style="color:#999;margin:12px 0 0">Illustration, not an official document.</p></div>
</div></section>

<section class="white"><div class="wrap">
 <div class="section-head"><div class="kicker">At a glance</div><h2>What you <span class="hl">get</span></h2></div>
 <div class="grid g4">
  <div class="card stat"><b>10 years</b><span class="note">Residency, renewable as long as you keep qualifying</span></div>
  <div class="card stat"><b>Family</b><span class="note">Sponsor your spouse and children</span></div>
  <div class="card stat"><b>No sponsor</b><span class="note">You don't need an employer to sponsor you</span></div>
  <div class="card stat"><b>Time abroad</b><span class="note">Not cancelled by long stays outside the UAE</span></div>
 </div>
</div></section>

<section><div class="wrap prose" style="max-width:900px">
 <div class="kicker">Eligibility</div>
 <h2 style="margin-top:0">Who qualifies <span class="hl">through property?</span></h2>
 <ul>
  <li><b>Value of AED 2 million or more.</b> The value that counts is the one recorded by the Land Department, not a bank valuation.</li>
  <li><b>One or several properties.</b> You can usually combine more than one property to reach the threshold.</li>
  <li><b>Joint ownership.</b> Co-owners can apply if each person's share meets the threshold (spouses may be treated differently).</li>
  <li><b>Mortgaged property</b> can count, usually with a no-objection letter from the bank. Rules on how much must already be paid have changed over time.</li>
  <li><b>Off-plan property</b> can count when bought from approved developers, subject to conditions on the amount paid. Confirm the current position before you rely on it.</li>
 </ul>
 <div class="callout"><b>Smaller budget?</b> Property worth less than AED 2M may still qualify for a shorter investor residence visa. Ask us for the current options.</div>

 <h2>How to apply, <span class="hl">step by step</span></h2>
 <ol class="timeline">
  <li><h3>Buy and register the property</h3><p>Make sure the title deed (or Oqood for off-plan) is in your name and shows the value.</p></li>
  <li><h3>Get the property valuation / eligibility confirmation</h3><p>In Dubai this is handled through the Land Department's services, which confirm the property meets the investor criteria.</p></li>
  <li><h3>Apply for the Golden Visa</h3><p>Apply through the official channels (GDRFA in Dubai, ICP for other emirates), often via a Land Department or Amer service centre.</p></li>
  <li><h3>Medical test and Emirates ID biometrics</h3><p>Complete the medical fitness test and fingerprints in the UAE.</p></li>
  <li><h3>Receive your visa and Emirates ID</h3><p>Then apply for your family members as your dependants.</p></li>
 </ol>

 <h2>Documents you'll <span class="hl">typically need</span></h2>
 <ul><li>Passport copy (valid for at least six months) and a recent photo</li><li>Title deed or Oqood certificate</li><li>Bank no-objection letter, if the property is mortgaged</li><li>Payment receipts or a statement of account for off-plan property</li><li>Health insurance valid in the UAE</li></ul>

 <h2>What does it <span class="hl">cost?</span></h2>
 <p>Expect government application and issuance fees, the medical test, Emirates ID and insurance, plus fees for each family member. Totals vary by emirate, channel and family size, so ask us for an up-to-date estimate before you start.</p>
 <div class="callout">Rules and fees change. Always confirm current requirements with the Dubai Land Department, GDRFA or ICP before you buy a property for a visa.</div>
</div></section>

<section class="tint" id="gv-check"><div class="wrap"><div class="section-head"><div class="kicker">Quick check</div><h2>Does your property <span class="hl">qualify?</span></h2></div><div data-tool="golden-visa"></div></div></section>

<section><div class="wrap"><div class="section-head"><div class="kicker">AED 2M+</div><h2><span class="hl">Visa-eligible</span> projects</h2><p>New launches where the starting price meets the Golden Visa threshold on value.</p></div><div class="grid g3" id="gv-projects"></div>
<div class="btns" style="margin-top:24px"><a class="btn btn-black" href="projects.html?min=2000000">See all AED 2M+ projects →</a></div></div></section>
[[BAND]]''', "<script>SV.ready.then(function(){ SV.projects().then(function(l){ document.getElementById('gv-projects').innerHTML=l.filter(function(p){return p.priceFrom>=2e6}).slice(0,6).map(SV.projectCard).join(''); }); });</script>")

# ---------------- projects ----------------
page('projects.html', T('Off-plan Projects in the UAE'), 'The latest off-plan projects in Dubai, Abu Dhabi and Sharjah with starting prices, payment plans and handover dates, plus the checks to run before you pay.', 'data-wa="general"', '''
<section class="page-hero"><div class="wrap">
 <div class="crumb">PROJECTS · OFF-PLAN · UAE</div>
 <h1>Off-plan projects, <span class="hl">made clear.</span></h1>
 <p>The latest UAE launches with the starting price, payment plan, handover date and the checks to run before you pay a dirham.</p>
 <div class="statrow" id="stats"></div>
</div></section>
<section style="padding-top:20px"><div class="wrap">
 <div class="filters" role="search">
  <label class="sr" for="q">Search projects</label><input id="q" type="search" placeholder="Search project, developer or area">
  <label class="sr" for="fe">Emirate</label><select id="fe"><option value="">All emirates</option></select>
  <label class="sr" for="ft">Property type</label><select id="ft"><option value="">All types</option><option>Apartment</option><option>Townhouse</option><option>Villa</option><option>Penthouse</option></select>
  <label class="sr" for="fp">Budget</label><select id="fp"><option value="">Any budget</option><option value="0-1000000">Under AED 1M</option><option value="1000000-2000000">AED 1M – 2M</option><option value="2000000-5000000">AED 2M – 5M</option><option value="5000000-999999999">AED 5M+</option><option value="2000000-999999999">Golden Visa (AED 2M+)</option></select>
  <label class="sr" for="fs">Sort</label><select id="fs"><option value="">Newest first</option><option value="pa">Price: low to high</option><option value="pd">Price: high to low</option><option value="h">Handover: soonest</option></select>
 </div>
 <p class="note" id="count"></p>
 <div class="grid g3" id="list"></div>
</div></section>
[[BAND]]''', '''<script>
SV.ready.then(function(){ SV.projects().then(function(all){
  var $=function(i){return document.getElementById(i)}, qs=new URLSearchParams(location.search);
  var mn=qs.get('min')||(location.hash==='#gv'?'2000000':''); if(mn) $('fp').value = mn+'-999999999';
  var ems=[]; all.forEach(function(p){ if(ems.indexOf(p.emirate)<0) ems.push(p.emirate); }); ems.forEach(function(e){ $('fe').insertAdjacentHTML('beforeend','<option>'+SV.esc(e)+'</option>'); });
  var prices=all.map(function(p){return p.priceFrom}).filter(Boolean), devs={}; all.forEach(function(p){devs[p.developer]=1});
  $('stats').innerHTML='<div class="card stat"><b>'+all.length+'</b><span class="note">projects listed</span></div><div class="card stat"><b>'+SV.short(Math.min.apply(0,prices))+'</b><span class="note">lowest starting price</span></div><div class="card stat"><b>'+Object.keys(devs).length+'</b><span class="note">developers</span></div><div class="card stat dark"><b style="color:#FF7A70">AED 2M+</b><span class="note" style="color:#ccc">Golden Visa filter</span></div>';
  var hv=function(h){var m=String(h||'').match(/(Q(\\d)|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)?\\s*(\\d{4})/);return m?(+m[3])*10+(m[2]?+m[2]:5):99999;};
  function draw(){
    var q=$('q').value.toLowerCase(), e=$('fe').value, t=$('ft').value, pr=$('fp').value.split('-'), s=$('fs').value;
    var l=all.filter(function(p){
      if(q && (p.name+' '+p.developer+' '+p.area).toLowerCase().indexOf(q)<0) return false;
      if(e && p.emirate!==e) return false; if(t && p.types.indexOf(t)<0) return false;
      if(pr.length===2 && pr[0]!==''){ if(!p.priceFrom || p.priceFrom<+pr[0] || p.priceFrom>=+pr[1]) return false; }
      return true; });
    if(s==='pa') l.sort(function(a,b){return (a.priceFrom||9e9)-(b.priceFrom||9e9)});
    if(s==='pd') l.sort(function(a,b){return (b.priceFrom||0)-(a.priceFrom||0)});
    if(s==='h') l.sort(function(a,b){return hv(a.handover)-hv(b.handover)});
    $('count').textContent = l.length+' project'+(l.length===1?'':'s');
    $('list').innerHTML = l.length? l.map(SV.projectCard).join('') : '<div class="empty card">No projects match. Try a wider budget, or <a href="#project-check">ask us</a>.</div>';
  }
  ['q','fe','ft','fp','fs'].forEach(function(i){ $(i).addEventListener('input',draw); }); draw();
});});
</script>''')

# ---------------- project ----------------
page('project.html', T('Project'), 'Off-plan project details: price, payment plan, handover and checks.', 'data-wa="project"', '''
<section class="page-hero" style="padding-bottom:20px"><div class="wrap" id="pd">
 <p class="note">Loading project…</p>
</div></section>
<section style="padding-top:20px"><div class="wrap grid g2" style="gap:40px;align-items:start">
 <div id="pd-body"></div>
 <div id="pd-form" data-lead-form="project" data-manual="1"></div>
</div></section>
<section class="tint"><div class="wrap"><div class="section-head"><div class="kicker">Plan the payments</div><h2>What will this project <span class="hl">cost you?</span></h2></div><div id="pd-tool"></div></div></section>
<section><div class="wrap"><div class="section-head"><div class="kicker">Before you pay</div><h2>Run the <span class="hl">10 checks.</span></h2></div><div data-tool="safety-check"></div></div></section>
<section class="white"><div class="wrap"><div class="section-head"><div class="kicker">More projects</div><h2>You might <span class="hl">also like</span></h2></div><div class="grid g3" id="more"></div></div></section>
''', '''<script>
SV.ready.then(function(){ SV.projects().then(function(all){
  var slug=new URLSearchParams(location.search).get('p')||location.hash.slice(1), p=all.filter(function(x){return x.slug===slug})[0], E=SV.esc;
  if(!p){ document.getElementById('pd').innerHTML='<h1>Project not found</h1><p><a href="projects.html">Back to all projects</a></p>'; return; }
  document.title = p.name+' by '+p.developer+' | Emirates Realty Group';
  var md=document.querySelector('meta[name=description]'); if(md) md.content=p.name+' in '+p.area+', '+p.emirate+' by '+p.developer+'. '+(p.priceFrom?'From '+SV.aed(p.priceFrom)+'. ':'')+'Payment plan, handover and checks.';
  var wa=SV.wa('project',{project:p.name,code:p.slug.toUpperCase()});
  var gal=[p.image].concat(p.gallery||[]);
  document.getElementById('pd').innerHTML='<div class="crumb"><a href="projects.html">Projects</a> / '+E(p.area)+'</div>'+
   '<span class="p-dev">'+E(p.developer)+'</span><h1 style="font-size:clamp(2.2rem,5vw,3.8rem)">'+E(p.name)+'</h1>'+
   '<p>📍 '+E(p.area)+', '+E(p.emirate)+' · '+E(p.types)+'</p>'+
   '<div class="gallery"><img src="'+E(gal[0])+'" alt="'+E(p.name)+'" width="1200" height="750" fetchpriority="high">'+(gal.length>1?'<div class="side">'+gal.slice(1,3).map(function(g){return '<img src="'+E(g)+'" alt="'+E(p.name)+' render" loading="lazy" width="600" height="375">'}).join('')+'</div>':'')+'</div>'+
   '<div class="facts" style="margin-top:20px"><div><span>Starting from</span><b>'+(p.priceFrom?SV.aed(p.priceFrom):'On request')+'</b></div><div><span>Payment plan</span><b>'+E(SV.planShort(p.paymentPlan))+'</b></div><div><span>Handover</span><b>'+E(p.handover||'TBC')+'</b></div><div><span>Golden Visa</span><b>'+(p.priceFrom>=2e6?'Eligible on value ✓':'From AED 2M units')+'</b></div></div>';
  document.getElementById('pd-body').innerHTML='<div class="kicker">About the project</div><p style="font-size:1.15rem">'+E(p.description||'Ask us for the full brochure, floor plans and availability.')+'</p>'+
   (p.units?'<h3>Homes</h3><p>'+E(p.units)+'</p>':'')+
   (p.paymentPlan?'<h3>Payment plan</h3><p>'+E(p.paymentPlan)+'</p>':'')+
   (p.amenities&&p.amenities.length?'<h3>Highlights</h3><div class="chips">'+p.amenities.map(function(a){return '<span>'+E(a)+'</span>'}).join('')+'</div>':'')+
   '<div class="btns" style="margin-top:24px"><a class="btn btn-wa" target="_blank" rel="noopener" href="'+wa+'">'+SV.WA_ICON+' Get the brochure on WhatsApp</a></div>'+
   '<p class="note" style="margin-top:18px">Prices, plans and availability come from developer materials and change often. We confirm the latest figures when you enquire.</p>';
  SV.leadForm(document.getElementById('pd-form'),{type:'project: '+p.name,title:'Get the price list & floor plans',sub:'For '+p.name+'. We reply on WhatsApp, usually within the hour.',project:p.name,button:'Send me the details'});
  var t=document.getElementById('pd-tool'); SV.renderTool(t,'payment-plan');
  if(p.priceFrom){ var r=t.querySelector('#pp-price'); r.value=Math.min(15000000,p.priceFrom); }
  var m=String(p.paymentPlan||'').match(/^(\\d+)\\/(\\d+)/); if(m){ var a=+m[1], b=+m[2]; t.querySelector('#pp-down').value=Math.min(20,a); t.querySelector('#pp-build').value=a-Math.min(20,a); t.querySelector('#pp-hand').value=b; t.querySelector('#pp-post').value=0; }
  t.querySelector('.tool-body').dispatchEvent(new Event('input',{bubbles:true}));
  document.getElementById('more').innerHTML=all.filter(function(x){return x.slug!==p.slug && (x.emirate===p.emirate)}).slice(0,3).map(SV.projectCard).join('');
  var fl=document.querySelector('.wa-float'); if(fl) fl.href=wa;
});});
</script>''')

# ---------------- guide pages ----------------
FOOT_NOTE = 'General information, not legal, tax or financial advice. Fees and rules change; confirm the current position with the Dubai Land Department, RERA, your bank or a qualified adviser. Emirates Realty Group · Dubai property, explained floor by floor.'
def guide(fname, title, desc, kicker, h1, gname, body, cta):
    page(fname, T(title), desc, 'data-wa="guide"', f'''
<section><div class="wrap"><article class="guide-doc prose">
 <div class="crumb no-print"><a href="guides.html">Free guides</a> / {kicker}</div>
 <img src="assets/img/logo-mark.svg" width="45" height="56" alt="Emirates Realty Group">
 <div class="kicker" style="margin-top:14px">{kicker}</div><h1 style="font-size:clamp(2.2rem,5vw,3.4rem)">{h1}</h1>
 <div class="btns no-print" style="margin:10px 0 24px"><button class="btn btn-black" onclick="window.print()">Save as PDF / print</button><a class="btn btn-wa" data-wa-link="guide" data-guide="{gname}" href="#">{WA} Ask a question</a></div>
{body}
<p class="no-print">{cta}</p>
 <div class="callout">{FOOT_NOTE}</div>
</article></div></section>
''', extra_head='\n' + GUIDE_CSS)

guide('guide-buying-costs.html', 'The UAE Buying Cost Checklist', 'Every fee from offer to keys when buying property in Dubai, the yearly costs after, and a worksheet for your own numbers.',
 "Buyer's guide · 2026", 'The real cost of <span class="hl">buying in Dubai</span>', 'The UAE Buying Cost Checklist', '''
<p>The listing price is where your budget starts. Use this checklist to see every cost from offer to keys, and every year after.</p>
<h2>1. Government fees (Dubai)</h2>
<table><tr><th>Fee</th><th>Typical amount</th><th>Who pays</th></tr>
<tr><td>DLD transfer fee</td><td>4% of the price</td><td>Buyer (by convention)</td></tr>
<tr><td>Title deed / admin</td><td>About AED 580 (apartments), more for land</td><td>Buyer</td></tr>
<tr><td>Registration trustee</td><td>AED 4,000 + VAT (AED 2,000 + VAT under AED 500K)</td><td>Buyer</td></tr>
<tr><td>Off-plan Oqood registration</td><td>4% of the price + admin, at booking</td><td>Buyer (sometimes waived by developers)</td></tr></table>
<h2>2. Agency</h2><p>On a resale, a buyer's agent usually charges 2% of the price + 5% VAT. Buying off-plan directly from the developer usually has no buyer's commission.</p>
<h2>3. Mortgage costs</h2>
<table><tr><th>Cost</th><th>Typical amount</th></tr><tr><td>Mortgage registration</td><td>0.25% of the loan + about AED 290</td></tr><tr><td>Valuation</td><td>About AED 2,500 – 3,500</td></tr><tr><td>Arrangement fee</td><td>Up to 1% of the loan</td></tr><tr><td>Life & property insurance</td><td>Monthly, set by the bank</td></tr></table>
<h2>4. Resale extras</h2><ul><li>Developer NOC fee (about AED 500 – 5,000 + VAT)</li><li>Mortgage release fees if the seller has a loan</li><li>Snagging inspection (optional, recommended)</li></ul>
<h2>5. Every year after</h2><ul><li>Service charges, per sq ft (check the building's figure published by DLD)</li><li>Chiller / district cooling, if not included</li><li>Home insurance</li><li>Property management, typically 5–8% of the rent, if letting</li><li>Holiday-home permits and fees, if letting short-term</li></ul>
<h2>6. Your worksheet</h2>
<table><tr><th>Item</th><th>My number (AED)</th></tr><tr><td>Price</td><td></td></tr><tr><td>DLD 4%</td><td></td></tr><tr><td>Trustee + admin</td><td></td></tr><tr><td>Agent 2% + VAT</td><td></td></tr><tr><td>Mortgage costs</td><td></td></tr><tr><td>Down payment</td><td></td></tr><tr><td><b>Cash needed on day one</b></td><td></td></tr></table>''',
 '<a class="btn btn-brand" href="tools.html#true-cost">Work it out with the calculator →</a>')

guide('guide-off-plan-safety.html', 'Off-Plan Safety Checklist', 'How Dubai escrow protects off-plan buyers, what happens if a project stalls, and the 10 checks to make before you pay.',
 "Investor's guide · 2026", 'Is your off-plan <span class="hl">money safe?</span>', 'Off-Plan Safety Checklist', '''
<p>Dubai's escrow system is one of the strongest protections for off-plan buyers in the region, but it only protects money that actually goes into the right account. Here's how it works and what to check.</p>
<h2>1. How escrow protects you</h2><ul><li>Each project has its own escrow account at an approved bank, registered with the Land Department.</li><li>Your money can only be used to build your project.</li><li>Funds are released in stages against construction progress, verified by engineers.</li><li>A retention (typically 5%) is held for a year after completion.</li><li>If a project stalls, the authorities step in to complete it or refund buyers.</li></ul>
<h2>2. Before you book</h2><ul><li>Look up the developer and the project in the Dubai REST app.</li><li>Ask for the escrow account details in writing and compare them with the app.</li><li>Check your broker's BRN card.</li><li>Read the SPA: price, plan, handover date, delay and resale clauses.</li></ul>
<h2>3. When you pay</h2><ul><li>Pay only into the project's escrow account, never cash or a personal account.</li><li>Keep every receipt, in the project's name.</li><li>Make sure your purchase is registered on Oqood and ask for the certificate.</li></ul>
<h2>4. During construction</h2><ul><li>Compare the completion percentage in the app with each payment milestone.</li><li>Save developer updates and handover notices.</li></ul>
<h2>5. If it goes wrong</h2><p>Contact the developer in writing, then the Land Department / RERA. Keep your SPA, receipts and Oqood certificate together, and take legal advice if needed.</p>
<h2>6. The 10 checks</h2>
<table><tr><th>#</th><th>Check</th><th>Done</th></tr>
<tr><td>1</td><td>Developer registered with RERA</td><td>☐</td></tr><tr><td>2</td><td>Project registered with its own escrow account</td><td>☐</td></tr><tr><td>3</td><td>Payment details match that escrow account</td><td>☐</td></tr><tr><td>4</td><td>Escrow account written into the SPA</td><td>☐</td></tr><tr><td>5</td><td>Purchase registered on Oqood</td><td>☐</td></tr><tr><td>6</td><td>Broker is RERA-registered (BRN)</td><td>☐</td></tr><tr><td>7</td><td>Instalments linked to construction progress</td><td>☐</td></tr><tr><td>8</td><td>Handover date and delay clauses read</td><td>☐</td></tr><tr><td>9</td><td>Developer's track record checked</td><td>☐</td></tr><tr><td>10</td><td>Every receipt in the project's name</td><td>☐</td></tr></table>''',
 '<a class="btn btn-brand" href="tools.html#safety-check">Run the interactive check →</a>')
