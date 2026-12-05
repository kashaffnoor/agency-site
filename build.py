#!/usr/bin/env python3
"""Raabta website generator.

Edit the content in this file, then run:  python3 build.py
It writes the static pages (index.html, about.html, ...) next to this file.
Shared header and footer live in head(), header() and footer().
"""
from html import escape as e

SITE = "Raabta"
EMAIL = "info@raabtadigital.com"
LINKEDIN = "https://www.linkedin.com"   # placeholder, replace with company LinkedIn
INSTAGRAM = "https://www.instagram.com"  # placeholder, replace with company Instagram

NAV = [("services.html", "Services"), ("industries.html", "Industries"), ("work.html", "Work"),
       ("pricing.html", "Pricing"), ("about.html", "About"), ("team.html", "Team"), ("insights.html", "Insights")]

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="11" cy="20" r="7" fill="#65001f" '
        'stroke="#e8456f" stroke-width="2"/><circle cx="29" cy="20" r="7" fill="#fff"/><path d="M18 20h4" '
        'stroke="#e8456f" stroke-width="3" stroke-linecap="round"/></svg>')


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:image" content="assets/raabta-app-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=Sora:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
'''


def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header>
  <div class="top"><span>✦ Free discovery consultation</span><span>Working with the USA, UK, UAE, Europe &amp; Japan</span></div>
  <nav class="nav" aria-label="Main">
    <a class="logo" href="index.html" aria-label="{SITE} home"><img class="rmark" src="assets/raabta-r-burgundy.png" alt="" width="305" height="223"><span class="wm">RAABTA</span></a>
    <div class="links" id="links">{links}<a class="mcta" href="contact.html">Contact</a></div>
    <button class="menu" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="links">☰</button>
    <a class="btn" href="contact.html">Book a discovery call <span class="arr">↗</span></a>
  </nav>
</header>
<main id="main">
'''


def footer(scripts=""):
    return f'''</main>
<footer>
  <div class="wrap">
    <div class="fc">
      <div><a class="logo flogo" href="index.html" aria-label="{SITE} home"><img class="rmark" src="assets/raabta-r-burgundy.png" alt="" width="305" height="223" loading="lazy"><span class="wm">RAABTA</span></a><span class="ftl">Connect. Automate. <i>Grow.</i></span>
        <p class="fp">We connect businesses to what's next through AI, technology and digital growth.</p>
        <p class="ftag">Connection is everything.</p></div>
      <div><h4>Company</h4><a href="about.html">About</a><a href="industries.html">Industries</a><a href="work.html">Our work</a><a href="team.html">Team</a><a href="insights.html">Insights</a></div>
      <div><h4>Solutions</h4><a href="services.html#automate">AI &amp; Automation</a><a href="services.html#grow">Digital Growth</a><a href="services.html#build">Web Development</a><a href="services.html#build">Branding</a><a href="services.html#grow">E-commerce</a></div>
      <div><h4>Connect</h4><a href="contact.html">Contact</a><a href="{LINKEDIN}">LinkedIn</a><a href="{INSTAGRAM}">Instagram</a>
        <h4 class="nlh">Stay connected</h4><p>Practical insights on AI, automation and business growth.</p>
        <div class="nl"><input type="email" placeholder="Your email" aria-label="Newsletter email"><button type="button" aria-label="Subscribe">↗</button></div><p class="nlm" role="status"></p></div>
    </div>
    <div class="copy"><span>© 2026 {SITE}. All rights reserved.</span><span>Connecting businesses worldwide.</span></div>
  </div>
</footer>
<script src="script.js"></script>
{scripts}</body>
</html>
'''


def page_hero(label, title, intro, extra=""):
    paras = "".join(f"<p>{p}</p>" for p in intro)
    return f'''<section class="phero">
  <svg class="constel" viewBox="0 0 400 300" aria-hidden="true"><g stroke="#e8456f" stroke-opacity=".35"><path d="M40 220L130 140L230 180L320 70L370 150M130 140L170 40L320 70M230 180L280 260"/></g><g fill="#f5f1f0"><circle cx="40" cy="220" r="3"/><circle cx="130" cy="140" r="4"/><circle cx="230" cy="180" r="3"/><circle cx="170" cy="40" r="3"/><circle cx="370" cy="150" r="3"/><circle cx="280" cy="260" r="3"/></g><circle cx="320" cy="70" r="9" fill="#65001f" stroke="#e8456f" stroke-width="2"/></svg>
  <div class="wrap">
    <div class="label">{label}</div>
    <h1 class="ph1">{title}</h1>
    <div class="plead">{paras}</div>{extra}
  </div>
</section>
'''


def items(lst, cls="list"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(x)}</li>" for x in lst) + "</ul>"


def cta_band(title, text, primary, secondary=None):
    sec = f'<a class="btn line" href="{secondary[0]}">{secondary[1]}</a>' if secondary else ""
    return f'''<section class="band bur ctab">
  <div class="wrap rv">
    <h2 class="ctat">{title}</h2>
    <p>{text}</p>
    <div class="row"><a class="btn" href="{primary[0]}">{primary[1]} <span class="arr">↗</span></a>{sec}</div>
  </div>
</section>
'''


def chead(label, title, sub=""):
    sb = f'<p class="csub">{sub}</p>' if sub else ""
    return f'<div class="chead"><div class="label">{label}</div><h2>{title}</h2>{sb}</div>'


def section_head(label, title, side=""):
    s = f'<p class="side">{side}</p>' if side else ""
    return f'<div class="head"><div><div class="label">{label}</div><h2>{title}</h2></div>{s}</div>'


ICON = {
    "agent": '<rect x="4" y="7" width="16" height="13" rx="3"/><path d="M9 13h.01M15 13h.01M12 3v4M9 17h6"/>',
    "flow": '<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="19" r="2.5"/><path d="M7.5 6h9M6.5 8l4.3 8.6M17.5 8l-4.3 8.6"/>',
    "lead": '<path d="M3 4h18l-7 8v6l-4 2v-8z"/>',
    "mkt": '<path d="M3 11v4l12 5V6L3 11z"/><path d="M15 9a4 4 0 0 1 0 8"/>',
    "code": '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 9l-2.5 2L8 13M16 9l2.5 2L16 13M13 8l-2 6M8 21h8"/>',
    "brand": '<path d="M12 2l3 6.5 7 .9-5.2 4.8 1.4 7L12 17.8 5.8 21.2l1.4-7L2 9.4l7-.9z"/>',
}


def icon(k):
    return f'<div class="ic"><svg viewBox="0 0 24 24">{ICON[k]}</svg></div>'



FAQ = [
    ("What does Raabta do?",
     "Raabta is an AI-first digital agency. We help businesses automate operations with AI agents and workflow automation, grow with digital marketing and lead generation, and build websites, software and brands."),
    ("Do you work with businesses outside Pakistan?",
     "Yes. We are based in Islamabad and work remotely with businesses in the United States, United Kingdom, United Arab Emirates, Europe and Japan. We schedule calls in your time zone."),
    ("What kind of work can AI automation handle?",
     "Repetitive, rule-based work is the best place to start: handling inquiries, qualifying leads, extracting data from documents and CVs, updating your CRM, scheduling and sending follow-ups."),
    ("Will automation replace my team?",
     "No. We design automation to remove repetitive tasks so your team can focus on judgment, relationships and decisions. Important steps stay human-reviewed."),
    ("Do you work with recruitment and staffing agencies?",
     "Yes, recruitment is our featured focus. We automate candidate intake, CV parsing, screening support, CRM updates, interview scheduling and candidate communication."),
    ("How much does a project cost?",
     "We don't sell fixed packages. After a discovery call we send a custom proposal based on complexity, integrations, timeline and ongoing support. Engagements can be project-based, a monthly retainer, or implementation plus monthly management."),
    ("How long does a project take?",
     "It depends on scope and integrations. Your proposal includes a clear timeline and milestones before any work starts."),
    ("How do you handle our data?",
     "We design every solution around your data-protection requirements and applicable regulations, and use only the access each workflow needs."),
    ("How do we get started?",
     "Book a free discovery call. We review your requirements, discuss your goals with you, and then share a suitable approach, scope and proposal."),
]

pages = {}

# ---------------------------------------------------------------- HOME
home = page = ""
home = head("Raabta – AI Automation & Digital Growth Agency",
            "AI automation, digital marketing and technology solutions helping businesses grow smarter.")
home += header("index.html")
home += f'''<section class="ghero" id="home">
  <canvas class="globe" id="globe" role="img" aria-label="Animated globe: Raabta connecting Islamabad with the USA, UK, UAE, Europe and Japan"></canvas>
  <div class="htext">
    <div class="kick">AI-powered growth. Human-centered thinking.</div>
    <h1 class="gh"><span>We connect businesses</span><em>to what's next.</em></h1>
    <p class="sub">We help ambitious businesses automate operations, accelerate growth and build better digital experiences through AI, intelligent automation, marketing and technology.</p>
    <div class="hbtns"><a class="btn" href="contact.html">Book a discovery call <span class="arr">↗</span></a><a class="btn line" href="services.html">Explore our solutions</a></div>
  </div>
  <div></div>
  <div class="gfoot"><p class="live"><b>Now connecting</b><span id="route">Islamabad</span></p></div>
</section>
<section class="trusted" aria-label="Partners">
  <div class="wrap trow">
    <p class="tlabel">Trusted by businesses in<br><b>Pakistan, Japan &amp; the USA</b></p>
    <div class="tlogos">
      <a href="https://www.arbotrix.com/" target="_blank" rel="noopener" title="Arbotrix, Pakistan"><img src="assets/partners/arbotrix.png" alt="Arbotrix" height="46" loading="lazy"></a>
      <a href="https://tech-crea.com/" target="_blank" rel="noopener" title="CREA Inc., Japan"><img src="assets/partners/crea.png" alt="CREA" height="40" loading="lazy"></a>
      <a href="https://medphoenixrcm.com/" target="_blank" rel="noopener" title="MedPhoenix RCM, USA"><img src="assets/partners/medphoenix.png" alt="MedPhoenix RCM" height="50" loading="lazy"></a>
      <a href="https://careaxisus.com/" target="_blank" rel="noopener" title="CareAxis, USA"><img src="assets/partners/careaxis.png" alt="CareAxis" height="50" loading="lazy"></a>
    </div>
  </div>
</section>
<div class="ticks">
  <div class="tick" aria-hidden="true"><div class="run" data-tick="AI agents|Workflow automation|Lead generation|Web development|Branding|E-commerce"></div></div>
  <div class="tick alt" aria-hidden="true"><div class="run" data-tick="Automate|Grow|Build|Automate|Grow|Build"></div></div>
</div>

<section class="band">
  <div class="wrap intro2">
    <div class="rv">
      <div class="label">Introduction</div>
      <h2>Your business has potential. Let's connect it to the right technology.</h2>
      <div class="prose">
        <p>Growth shouldn't mean more manual work, disconnected tools or complicated processes.</p>
        <p>At Raabta, we combine AI engineering, business automation, digital marketing and creative technology to help companies work smarter and compete confidently.</p>
        <p class="hl">We don't just deliver individual services. We build connected solutions around your business goals.</p>
      </div>
    </div>
    <figure class="introimg rv"><div class="ph"><img src="assets/photos/team.jpg" alt="A team collaborating around a laptop" width="900" height="506" loading="lazy"></div><figcaption><b>Strategy · Creativity · Technology</b>One connected team around your goals.</figcaption></figure>
  </div>
</section>

<section class="band blk">
  <div class="wrap">
    {chead("Our core pillars", "Three ways we move your business forward.")}
    <div class="pillars">
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/automate.jpg" alt="Robotic automation line" width="900" height="564" loading="lazy"></div><span class="pn">01</span><h3>Automate</h3><p class="ps">Intelligent business systems</p><p class="pb">Give your team more time to focus on what matters.</p><p>We build AI-powered agents, automated workflows and connected business systems that reduce repetitive tasks and improve operational efficiency.</p><a class="more" href="services.html#automate">Explore AI &amp; Automation →</a></article>
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/grow.jpg" alt="Analytics dashboard on a screen" width="900" height="600" loading="lazy"></div><span class="pn">02</span><h3>Grow</h3><p class="ps">Digital growth systems</p><p class="pb">Turn the right attention into real opportunities.</p><p>We combine digital marketing, lead generation, SEO, paid campaigns and conversion optimization to help businesses attract and convert customers.</p><a class="more" href="services.html#grow">Explore Digital Growth →</a></article>
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/build.jpg" alt="Developer writing code at a laptop" width="900" height="601" loading="lazy"></div><span class="pn">03</span><h3>Build</h3><p class="ps">Digital experiences &amp; technology</p><p class="pb">Build a stronger foundation for your next stage.</p><p>From high-performing websites to custom applications and distinctive brand identities, we create digital experiences that communicate value and support growth.</p><a class="more" href="services.html#build">Explore Development &amp; Branding →</a></article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    {chead("Featured solutions", "Technology that works around your business.")}
    <div class="svcs burtiles">
      {"".join(f'<article class="svc rv">{icon(k)}<h3>{t}</h3><p>{d}</p></article>' for k, t, d in [
        ("agent", "AI agents &amp; assistants", "Intelligent systems that support customer interactions, internal operations and business workflows."),
        ("flow", "Workflow automation", "Connect your applications, eliminate repetitive tasks and simplify everyday operations."),
        ("lead", "Lead generation &amp; sales automation", "Build a more consistent pipeline with smarter prospecting, qualification and follow-up systems."),
        ("mkt", "Digital marketing", "Reach relevant audiences through strategic campaigns, content and performance marketing."),
        ("code", "Web &amp; software development", "Create websites, applications and digital platforms designed around your business objectives."),
        ("brand", "Branding &amp; creative", "Develop a consistent identity that helps your business communicate clearly and stand out.")])}
    </div>
  </div>
</section>

<section class="band blk">
  <div class="wrap rec2">
    <div class="rv">
      <div class="label">Featured offer · Recruitment &amp; staffing</div>
      <h2>Recruitment operations automation.</h2>
      <p class="lead">Recruiters should spend their time with candidates and clients, not copying CVs into a CRM. We automate the repetitive parts of your hiring workflow and keep people in control of every decision.</p>
      <h3 class="rech">What we automate</h3>
      <ol class="autolist">{"".join(f'<li><span>{i+1:02d}</span>{x}</li>' for i, x in enumerate(["Candidate intake", "CV parsing &amp; data extraction", "Screening assistance", "CRM updates &amp; workflows", "Interview scheduling", "Candidate communication"]))}</ol>
      <p class="autonote">Every workflow stays human-reviewed: your recruiters approve the decisions that matter.</p>
      <div class="row"><a class="btn" href="contact.html">Discuss your recruitment workflow <span class="arr">↗</span></a><a class="btn line" href="industries.html#recruitment">See the industry page</a></div>
    </div>
    <figure class="recimg rv"><div class="ph"><img src="assets/photos/recruit.jpg" alt="A recruiter interviewing a candidate" width="900" height="600" loading="lazy"></div><figcaption><b>Human-reviewed</b>Your team approves every important step.</figcaption></figure>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    {chead("Why Raabta?", "Not another agency. A connected growth partner.")}
    <div class="grid4">
      {"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Business first", "We begin with your business objectives, not a predetermined list of services."),
        ("AI with purpose", "We implement technology where it creates meaningful business value."),
        ("Creative meets technical", "Our approach combines engineering, design, strategy and marketing."),
        ("Built for long-term growth", "We focus on solutions that can evolve alongside your business.")]))}
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    {chead("How we work", "From business challenge to real-world solution.")}
    <div class="flow rv">
      <div class="track" aria-hidden="true"><b></b><i></i></div>
      <div class="steps">
      {"".join(f'<div class="st" style="--i:{i}"><span class="node" aria-hidden="true"></span><em>0{i+1}</em><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Discover", "Understand your business, processes, customers and goals."),
        ("Strategize", "Identify opportunities and develop a solution roadmap."),
        ("Build &amp; implement", "Design, develop, integrate and launch the right solution."),
        ("Optimize &amp; grow", "Measure outcomes, improve performance and support your next stage.")]))}
      </div>
    </div>
  </div>
</section>

<section class="band alt">
  <div class="wrap center rv">
    {chead("Our work", "Real challenges. Thoughtful solutions.", "Client projects for CREA in Japan, MedPhoenix RCM and CareAxis in the USA, and Arbotrix in Pakistan, across AI, development, SEO and growth.")}
    <a class="btn" href="work.html">Explore our work <span class="arr">↗</span></a>
  </div>
</section>

<section class="band cities">
  <div class="wrap">
    {chead("Global reach", "Different markets. One connected approach.", "We collaborate remotely with ambitious businesses across the United States, United Kingdom, United Arab Emirates, Europe and Japan.")}
    <div class="citygrid">
      <figure class="city rv c1"><img src="assets/photos/nyc.jpg" alt="New York skyline at night" width="700" height="346" loading="lazy"><figcaption><b>United States</b>New York · San Francisco · Chicago</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/london.jpg" alt="London skyline at night" width="700" height="467" loading="lazy"><figcaption><b>United Kingdom &amp; Europe</b>London · Berlin · Amsterdam</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/dubai.jpg" alt="Dubai skyline at night" width="700" height="467" loading="lazy"><figcaption><b>United Arab Emirates</b>Dubai · Abu Dhabi</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/tokyo.jpg" alt="Tokyo skyline at night" width="700" height="933" loading="lazy"><figcaption><b>Japan</b>Tokyo · Nagoya</figcaption></figure>
      <div class="city hq rv"><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="11" cy="20" r="7" fill="#65001f" stroke="#e8456f" stroke-width="2"/><circle cx="29" cy="20" r="7" fill="#fff"/><path d="M18 20h4" stroke="#e8456f" stroke-width="3" stroke-linecap="round"/></svg><b>Headquarters</b><p>Islamabad, Pakistan</p><span>Calls scheduled in your time zone</span></div>
    </div>
  </div>
</section>
'''
home += f'''<section class="band founders2">
  <div class="wrap">
    {chead("Meet the founders", "The people behind the connection.", "Two equal co-founders with complementary strengths and one shared vision.")}
    <div class="fq rv">
      <div class="fqimg"><img src="assets/kashaf-cutout.webp" alt="Kashaf Noor, Co-Founder of Raabta" width="800" height="733" loading="lazy"></div>
      <div class="fqt">
        <span class="qm" aria-hidden="true">“</span>
        <blockquote>Marketing brings the right people to your door. Automation makes sure none of them are left waiting. When the two work together, growth stops being luck and becomes a system you can rely on.</blockquote>
        <p class="fname">Kashaf Noor</p><p class="frole">Co-Founder · Marketing, Automation &amp; Growth</p>
        <a class="more" href="team.html">Meet the team →</a>
      </div>
    </div>
    <div class="fq flip rv">
      <div class="fqimg"><img src="assets/minahil-cutout.webp" alt="Minahil Noor, Co-Founder of Raabta" width="847" height="1100" loading="lazy"></div>
      <div class="fqt">
        <span class="qm" aria-hidden="true">“</span>
        <blockquote>A brand is the feeling people carry after they meet you. We shape that identity with care, then produce content that tells the same clear story everywhere your audience looks.</blockquote>
        <p class="fname">Minahil Noor</p><p class="frole">Co-Founder · Branding, Identity &amp; Production</p>
        <a class="more" href="team.html">Meet the team →</a>
      </div>
    </div>
  </div>
</section>
<section class="band alt" id="faq">
  <div class="wrap">
    {chead("FAQ", "Questions businesses ask us.", f'Can\'t find your answer? Write to <a class="ul" href="mailto:{EMAIL}">{EMAIL}</a>.')}
    <div class="faq narrow">{"".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))}</div>
  </div>
</section>
'''
home += cta_band("Your next chapter starts with a conversation.",
                 "Whether you're looking to automate your operations, improve customer acquisition or build something entirely new, let's explore what's possible.",
                 ("contact.html", "Let's talk about your project"), ("services.html", "Explore our services"))
import json
ld = [{"@context": "https://schema.org", "@type": "Organization", "name": SITE, "email": EMAIL, "slogan": "Connection is everything.",
       "description": "AI-first digital agency for automation, digital growth, web development and branding.",
       "address": {"@type": "PostalAddress", "addressLocality": "Islamabad", "addressCountry": "PK"},
       "areaServed": ["US", "GB", "AE", "EU", "JP"],
       "founder": [{"@type": "Person", "name": "Kashaf Noor"}, {"@type": "Person", "name": "Minahil Noor"}]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
          {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
home += footer('<script src="globe.js"></script>\n<script type="application/ld+json">' + json.dumps(ld) + '</script>\n')
pages["index.html"] = home

# ---------------------------------------------------------------- ABOUT
p = head("About Raabta – Our Vision & Approach",
         "Meet Raabta, an AI-first agency connecting business strategy, technology and digital growth.")
p += header("about.html")
p += page_hero("About Raabta", "Built on connection. <em>Driven by innovation.</em>", [
    "Raabta is an AI-first digital agency bringing together intelligent technology, creative thinking and business strategy.",
    "We help businesses navigate digital transformation by connecting the right tools, people and processes. From intelligent automation to digital marketing and software development, our focus is simple: build solutions that solve real problems and create meaningful business value."])
p += f'''<section class="band alt">
  <div class="wrap split">
    <div class="rv"><div class="label">Our story</div><h2>Why we created Raabta.</h2></div>
    <div class="rv prose">
      <p>The business world is changing. Customers expect better experiences, teams need more efficient processes, and technology is creating new opportunities every day.</p>
      <p>But adopting technology isn't always straightforward. Businesses often work with disconnected agencies, tools and service providers, making growth unnecessarily complicated.</p>
      <p>We created Raabta to bring these capabilities together under one connected approach.</p>
      <p class="hl">Two founders, complementary expertise and one shared ambition: helping businesses move forward through intelligent technology.</p>
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap grid2">
    <div class="card lg rv"><div class="label">Our mission</div><p class="stmt">To make AI, automation and effective digital solutions accessible, practical and valuable for businesses worldwide.</p></div>
    <div class="card lg rv"><div class="label">Our vision</div><p class="stmt">To become a trusted global technology and growth partner, helping businesses build more intelligent, connected and sustainable operations.</p></div>
  </div>
</section>
<section class="band alt">
  <div class="wrap">
    {section_head("Our approach", "How we work with every business.")}
    <div class="grid4">
      {"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Understand before building", "Every solution starts with understanding the problem."),
        ("Technology with purpose", "We choose tools based on business value, not trends."),
        ("People remain central", "Automation should empower people, not remove the human judgment that matters."),
        ("Partnership beyond delivery", "Strong business relationships are built through transparency, communication and continuous improvement.")]))}
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {section_head("Our values", "What guides our work.")}
    <div class="values">
      {"".join(f'<div class="val rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
        ("Connection", "Strong relationships create stronger outcomes."),
        ("Innovation", "We continuously explore better ways to solve problems."),
        ("Integrity", "Transparency and accountability guide our work."),
        ("Execution", "Ideas matter, but implementation makes the difference."),
        ("Growth", "We build long-term value, not short-term noise.")])}
    </div>
  </div>
</section>
<section class="band alt">
  <div class="wrap quote rv">
    <div class="label">What we believe</div>
    <p class="big-q">Great businesses are built through great connections.</p>
    <p>Between ideas and execution. Between technology and people. Between businesses and their customers. That's what Raabta stands for.</p>
  </div>
</section>
'''
p += cta_band("Let's build something together.", "Tell us where you want your business to go, and we'll help you find the right way to get there.",
              ("contact.html", "Start a conversation"), ("services.html", "Explore our services"))
p += footer()
pages["about.html"] = p

# ---------------------------------------------------------------- SERVICES
DIVS = [
    ("automate", "01", "AI &amp; Intelligent Automation", "Make your business more intelligent.",
     "Let intelligent systems handle the repetitive work.",
     "We design and implement AI-powered solutions that help businesses reduce manual processes, improve response times and operate more efficiently.",
     ["AI agents and assistants", "Customer service automation", "Lead qualification and routing", "CRM automation and integrations",
      "Document processing", "Custom AI applications", "Business process automation", "AI consulting and implementation"],
     "Automate your business"),
    ("grow", "02", "Digital Growth &amp; Marketing", "Turn visibility into measurable growth.",
     "Turn attention into business opportunities.",
     "We help businesses attract the right audience, strengthen their online presence and build consistent customer acquisition systems.",
     ["B2B lead generation", "SEO and content marketing", "Google and Meta advertising", "Social media management",
      "Email marketing and outreach", "Conversion rate optimization", "E-commerce growth"],
     "Grow your audience"),
    ("build", "03", "Development, Branding &amp; Digital Experiences", "Build digital experiences that create trust.",
     "Digital experiences that move people to act.",
     "Your website should do more than look good. It should communicate your value, build trust and support your business objectives, backed by a brand people remember.",
     ["Business websites and landing pages", "Custom software development", "Web applications and integrations",
      "Shopify and e-commerce development", "UI/UX design", "Brand strategy and identity", "Graphic and creative design"],
     "Build your digital presence"),
]
p = head("AI Automation, Marketing & Development Services",
         "Explore AI agents, workflow automation, digital marketing, web development and branding.")
p += header("services.html")
p += page_hero("Services", "Solutions that connect <em>every part</em> of your business.", [
    "From customer acquisition to internal operations, we help businesses connect their strategy, people and technology through practical digital solutions.",
    "Our work is organised into three connected divisions: Automate, Grow and Build."],
    '<div class="chips jump"><a href="#automate">01 Automate</a><a href="#grow">02 Grow</a><a href="#build">03 Build</a><a href="#managed">Managed services</a></div>')
for i, (aid, n, t, pos, hl, desc, lst, cta) in enumerate(DIVS):
    p += f'''<section class="band{' alt' if i % 2 == 0 else ''}" id="{aid}">
  <div class="wrap div">
    <div class="rv">
      <span class="dn">{n}</span>
      <div class="label">{t}</div>
      <h2>{hl}</h2>
      <p class="pos">{pos}</p>
      <p class="lead">{desc}</p>
      <a class="btn" href="contact.html">{cta} <span class="arr">↗</span></a>
    </div>
    <div class="fcard rv"><h3>What we offer</h3>{items([x for x in lst], "list")}</div>
  </div>
</section>
'''
p += f'''<section class="band" id="managed">
  <div class="wrap feature">
    <div class="rv"><div class="label">Managed services · across all three divisions</div><h2>Your technology partner beyond launch.</h2>
      <p class="lead">Technology needs continuous improvement. We manage, monitor and optimize your automations, campaigns, websites and business systems so they keep delivering value every month.</p>
      <a class="btn" href="contact.html">Discuss a managed solution <span class="arr">↗</span></a></div>
    <div class="fcard rv"><h3>Ongoing support includes</h3>{items(["AI system monitoring", "Workflow maintenance", "Technical support", "Campaign management", "Performance reporting", "Continuous optimization"])}</div>
  </div>
</section>
'''
p += cta_band("Not sure where to start?", "Tell us about your business and we'll recommend the right mix of automation, growth and build work.",
              ("contact.html", "Book a discovery call"), ("industries.html", "See industries we serve"))
p += footer()
pages["services.html"] = p

# ---------------------------------------------------------------- INDUSTRIES
IND = [
    ("recruitment", "Recruitment &amp; staffing", "Hire smarter. Manage candidates more efficiently.",
     ["CV and document processing", "Candidate intake automation", "Recruitment workflow automation", "Interview scheduling",
      "Candidate communication systems", "Recruitment CRM integrations"], "", True),
    ("healthcare", "Healthcare &amp; medical practices", "Simplify operations. Improve administrative workflows.",
     ["Administrative workflow automation", "Appointment communication", "Patient inquiry management", "Document processing",
      "Reporting and data workflows", "Website and digital presence"],
     "Solutions involving patient information are designed around applicable privacy and healthcare regulations.", False),
    ("professional", "Professional services", "Spend less time on repetitive operations.",
     ["Client onboarding automation", "AI-powered knowledge assistants", "Document workflows", "CRM automation", "Lead management",
      "Email and communication workflows"], "", False),
    ("ecommerce", "E-commerce &amp; retail", "Build better customer experiences.",
     ["Shopify development", "Customer support automation", "Product content workflows", "E-commerce marketing",
      "Inventory and order workflow integrations", "Conversion optimization"], "", False),
    ("realestate", "Real estate", "Connect property businesses with better digital systems.",
     ["Lead capture and qualification", "Automated follow-ups", "CRM integrations", "Website development", "Property listing workflows",
      "Customer communication automation"], "", False),
    ("saas", "SaaS &amp; technology", "Build, launch and scale smarter products.",
     ["AI integration", "Custom software development", "Product websites", "Workflow automation", "Technical consulting",
      "Digital acquisition strategies"], "", False),
]
p = head("AI Solutions for Different Industries | Raabta",
         "Discover intelligent automation and digital growth solutions for modern businesses.")
p += header("industries.html")
p += page_hero("Industries we serve", "Intelligent solutions for businesses that want to <em>move forward.</em>", [
    "Every industry has different challenges. We help businesses identify opportunities where AI, automation and digital technology can make a meaningful difference."])
p += '<section class="band alt"><div class="wrap inds">'
for aid, t, tag, lst, note, feat in IND:
    p += f'''<article class="ind rv{' feat' if feat else ''}" id="{aid}">
  {'<span class="badge2">Featured focus</span>' if feat else ''}
  <h3>{t}</h3><p class="itag">{tag}</p>{items(lst)}
  {f'<p class="inote">{note}</p>' if note else ''}
</article>'''
p += '</div></section>\n'
p += cta_band("Your industry has unique opportunities. Let's identify yours.", "Share how your business runs today and we'll show you where automation and digital growth can help first.",
              ("contact.html", "Discuss your business"))
p += footer()
pages["industries.html"] = p

# ---------------------------------------------------------------- WORK
CLIENTS = [
    ("crea", "ai web", "CREA Inc.", "AI & manufacturing DX · Nagoya, Japan", "https://tech-crea.com/",
     ["Website development", "SEO / AEO / GEO", "AI & software development"],
     "Technical SEO clean-up (crawl errors, canonicals, broken links, backlink disavow), on-page and structured-data work for CREA's AI product pages, and a shift toward non-branded B2B keywords. We also build software with the team, including the admin dashboard for their AI phone service and work on their Knowledge AI platform."),
    ("medphoenix", "web mkt", "MedPhoenix RCM", "Medical billing & RCM · USA", "https://medphoenixrcm.com/",
     ["Website development", "SEO / AEO / GEO", "Marketing & lead generation"],
     "Rebuilt the website from WordPress into a fast, clean static site with the same design, then grew organic reach with state-by-state landing pages for US practices, AI-search optimization, organic LinkedIn content and an outbound email pipeline."),
    ("careaxis", "web mkt", "CareAxis", "Medical billing, coding & credentialing · USA", "https://careaxisus.com/",
     ["Website development", "SEO / AEO / GEO"],
     "Rebuilt the site as a modern static website with automated deployment, and run an ongoing SEO, AEO and GEO programme focused on turning search visibility into qualified leads."),
    ("arbotrix", "mkt", "Arbotrix", "Autonomous robotics · Islamabad, Pakistan", "https://www.arbotrix.com/",
     ["SEO / AEO / GEO", "Site management"],
     "SEO audit and ongoing search optimization for a robotics company selling service, inspection and agricultural robots across Pakistan, the GCC and Southeast Asia, so buyers find the right product pages from Google and AI search."),
]

WORK = [
    ("ai", "AI &amp; Intelligent Automation", "Recruitment intake automation", "Concept demo",
     "A demonstration workflow that reads incoming CVs, extracts candidate details, updates a recruitment CRM and drafts a reply for a recruiter to approve.",
     "CV parsing · LLM extraction · CRM integration · Human review"),
    ("web", "Software &amp; Web Development", "Raabta website & globe experience", "Internal project",
     "Our own website: a fast static build with an animated globe that shows Raabta connecting Pakistan with clients in the USA, UK, UAE, Europe and Japan.",
     "HTML · CSS · Canvas animation · Static hosting"),
    ("ai", "AI &amp; Intelligent Automation", "AI website assistant", "Internal demo",
     "A website assistant that answers questions from a company's own documents and hands qualified leads to the team.",
     "RAG · Vector search · Lead capture"),
]
p = head("Our Work – AI & Digital Projects | Raabta",
         "Explore our selected AI, automation, development and digital growth projects.")
p += header("work.html")
p += page_hero("Our work", "Turning ideas into <em>intelligent solutions.</em>", [
    "We combine technology, creativity and business strategy to build solutions that address real-world challenges.",
    "Here is the work we do for clients in Japan, the USA and Pakistan, followed by internal demos and concepts, clearly labelled."])
cats = [("all", "All"), ("ai", "AI & Intelligent Automation"), ("web", "Software & Web Development"), ("mkt", "Digital Marketing"),
        ("brand", "Branding & Creative"), ("ecom", "E-commerce")]
p += '<section class="band alt"><div class="wrap">'
on = ' class="on"'
p += '<div class="filters" role="group" aria-label="Filter projects">' + "".join(
    f'<button type="button" data-f="{k}"{on if k == "all" else ""}>{e(v)}</button>' for k, v in cats) + '</div>'
p += '<div class="works2">'
for logo, cats_, name, meta, url, svcs, desc in CLIENTS:
    chips = "".join(f"<span>{e(x)}</span>" for x in svcs)
    p += f'''<article class="cs client rv" data-c="{cats_}">
  <div class="cslogo"><img src="assets/partners/{logo}.png" alt="{e(name)} logo" loading="lazy"><span class="kind">Client project</span></div>
  <div class="csb"><small>{e(meta)}</small><h3>{e(name)}</h3><div class="svchips">{chips}</div><p>{e(desc)}</p><a class="more" href="{url}" target="_blank" rel="noopener">Visit {e(name)} ↗</a></div>
</article>'''
p += '<p class="demohead">Internal demos and concepts</p>'
for k, cat, title, kind, d, tech in WORK:
    art = ('<rect width="400" height="240" fill="#141316"/><g stroke="#e8456f" stroke-opacity=".5"><path d="M60 180L140 110L230 150L330 60"/></g>'
           '<circle cx="60" cy="180" r="6" fill="#f5f1f0"/><circle cx="140" cy="110" r="8" fill="#65001f" stroke="#e8456f" stroke-width="2"/>'
           '<circle cx="230" cy="150" r="6" fill="#f5f1f0"/><circle cx="330" cy="60" r="10" fill="#e8456f"/>') if k == "ai" else \
          ('<rect width="400" height="240" fill="#141316"/><circle cx="200" cy="300" r="190" fill="#1d0a0e" stroke="#e8456f" stroke-width="2"/>'
           '<path d="M120 170Q200 60 290 150" fill="none" stroke="#f08aa4" stroke-width="3"/><circle cx="120" cy="170" r="6" fill="#e8456f"/><circle cx="290" cy="150" r="6" fill="#fff"/>')
    p += f'''<article class="cs rv" data-c="{k}">
  <div class="csart"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{art}</svg><span class="kind">{kind}</span></div>
  <div class="csb"><small>{cat}</small><h3>{e(title)}</h3><p>{d}</p><p class="tech">{tech}</p></div>
</article>'''
p += ''
p += '</div><p class="none" hidden>No projects in this category yet.</p></div></section>'
p += f'''<section class="band">
  <div class="wrap split">
    <div class="rv"><div class="label">How we present our work</div><h2>Not just what it looks like. Why it was built.</h2>
      <p class="lead">The best portfolio explains why something was built, how it works and what value it creates.</p></div>
    <div class="rv"><ol class="csfmt">
      <li><b>Project overview</b>What was the project and who was it built for?</li>
      <li><b>The challenge</b>What business or technical problem needed to be addressed?</li>
      <li><b>Our solution</b>What did Raabta design, develop or implement?</li>
      <li><b>Technology &amp; execution</b>What tools, technologies and processes were involved?</li>
      <li><b>Results</b>What measurable improvements were achieved? Verified results only.</li>
    </ol></div>
  </div>
</section>
'''
p += cta_band("Have a project in mind?", "Let's create something meaningful together.", ("contact.html", "Start your project"))
p += footer()
pages["work.html"] = p

# ---------------------------------------------------------------- PRICING
PLANS = [
    ("Project-based engagement", "For businesses with a defined project.",
     "Ideal for websites, branding, AI implementations, software development and specific automation workflows.",
     ["Project discovery", "Defined scope and deliverables", "Development and implementation", "Testing and handover", "Agreed post-launch support"],
     "One-time project fee", False),
    ("Monthly growth partnership", "For businesses that need consistent execution.",
     "Ideal for digital marketing, SEO, content, lead generation and ongoing optimization.",
     ["Monthly strategy", "Agreed marketing deliverables", "Campaign management", "Performance tracking", "Regular reporting"],
     "Monthly retainer", False),
    ("AI &amp; automation partnership", "For businesses adopting intelligent operations.",
     "Ideal for organizations looking to automate workflows and integrate AI into their operations.",
     ["Process assessment", "Automation roadmap", "AI and workflow implementation", "Third-party integrations", "Testing and optimization",
      "Optional ongoing monitoring and maintenance"],
     "Implementation fee + monthly management", True),
    ("Dedicated development partnership", "For businesses requiring continuous technical execution.",
     "Ideal for custom software, web applications, AI development and ongoing engineering requirements.",
     ["Technical planning", "Dedicated project execution", "Development and integrations", "Testing and quality assurance", "Continuous improvement"],
     "Monthly or milestone-based", False),
]
p = head("AI Agency Pricing & Custom Solutions | Raabta",
         "Explore flexible project-based, monthly and managed AI service engagements.")
p += header("pricing.html")
p += page_hero("Pricing &amp; engagement", "The right investment for <em>the right solution.</em>", [
    "Every business is different. We build flexible engagement models based on your goals, technical requirements and expected outcomes."])
p += '<section class="band alt"><div class="wrap"><div class="plans2">'
for t, who, ideal, lst, eng, hot in PLANS:
    p += f'''<div class="pl rv{' hot' if hot else ''}">{'<span class="tag">Most requested</span>' if hot else ''}
  <h4>{t}</h4><p class="who">{who}</p><p>{ideal}</p>
  {items(lst, "")}
  <p class="eng"><span>Engagement</span>{eng}</p>
  <a class="btn" href="contact.html">Request a proposal <span class="arr">↗</span></a></div>'''
p += '</div></div></section>'
p += f'''<section class="band">
  <div class="wrap split">
    <div class="rv"><div class="label">How we determine pricing</div><h2>No unnecessary packages. No hidden surprises.</h2></div>
    <div class="rv"><p class="lead">Your proposal will depend on:</p>{items(["Project complexity", "Required integrations", "Delivery timeline", "Number of workflows or deliverables", "Ongoing maintenance requirements"])}</div>
  </div>
</section>
'''
p += cta_band("Tell us what you want to build.", "We'll recommend the right engagement model and send a clear proposal.",
              ("contact.html", "Request a custom proposal"))
p += footer()
pages["pricing.html"] = p

# ---------------------------------------------------------------- TEAM
p = head("Meet the Founders of Raabta",
         "Meet the people behind Raabta and discover our approach to business and technology.")
p += header("team.html")
p += page_hero("Meet the founders", "Two perspectives. <em>One shared vision.</em>", [
    "Raabta was founded by two individuals who share a passion for building meaningful connections between business, creativity and technology.",
    "We believe great solutions emerge when complementary expertise comes together."])
person = ('<svg viewBox="0 0 300 315" aria-hidden="true"><circle cx="230" cy="70" r="80" fill="#e8456f" opacity=".12"/>'
          '<circle cx="150" cy="125" r="58" fill="{c}"/><path d="M45 315c0-72 47-122 105-122s105 50 105 122z" fill="{c}"/></svg>')
p += f'''<section class="band alt">
  <div class="wrap founders">
    <article class="fd rv">
      <div class="fph"><img src="assets/kashaf-noor.jpg" alt="Kashaf Noor, Co-Founder of Raabta" width="600" height="600" loading="lazy"><span>Co-Founder</span></div>
      <div class="fdb"><h3>Kashaf Noor</h3><p class="fspec">Co-Founder · Business Strategy, AI &amp; Technology</p>
        <p>Kashaf brings experience across AI, robotics, intelligent systems, digital growth and business operations.</p>
        <p>Her focus is on business strategy, technology-led opportunities, partnerships and building solutions that connect innovation with real business needs.</p>
        <div class="focus"><b>Focus areas</b><div class="chips"><span>Business Strategy</span><span>AI &amp; Automation</span><span>Partnerships</span><span>Growth</span></div></div>
        <a class="more" href="https://www.linkedin.com/in/kashaf-noor-/">LinkedIn →</a></div>
    </article>
    <article class="fd rv">
      <div class="fph"><img src="assets/minahil-noor.jpg" alt="Minahil Noor, Co-Founder of Raabta" width="600" height="759" loading="lazy"><span>Co-Founder</span></div>
      <div class="fdb"><h3>Minahil Noor</h3><p class="fspec">Co-Founder · Brand &amp; Growth</p>
        <p>Minahil brings experience in social media management and content strategy, helping brands communicate clearly, build meaningful audience connections, and strengthen their digital presence.</p>
        <div class="focus"><b>Focus areas</b><div class="chips"><span>Social Media Strategy</span><span>Content Strategy</span><span>Brand Communication</span><span>Digital Growth</span></div></div>
        <a class="more" href="https://www.linkedin.com/in/minahilnoorr/">LinkedIn →</a></div>
    </article>
  </div>
</section>
<section class="band">
  <div class="wrap split">
    <div class="rv"><div class="label">Our shared approach</div><h2>Different strengths. Equal ownership. One direction.</h2></div>
    <div class="rv prose"><p>We operate as equal co-founders, bringing complementary strengths to one shared vision.</p>
      <p>Our work is guided by collaboration, accountability and a commitment to delivering meaningful value to our clients.</p>
      <p class="lead" style="margin-top:20px">Together we bring expertise across:</p>
      <div class="chips"><span>AI &amp; automation</span><span>Software &amp; web development</span><span>Digital marketing</span><span>Branding &amp; design</span><span>Business development</span></div></div>
  </div>
</section>
'''
p += cta_band("Let's connect and explore what we can build together.", "Start with a short discovery call. No pressure, just a conversation about your goals.",
              ("contact.html", "Start a conversation"))
p += footer()
pages["team.html"] = p

# ---------------------------------------------------------------- INSIGHTS
p = head("AI, Automation & Business Growth Insights | Raabta",
         "Practical insights on AI, automation, digital marketing and business transformation.")
p += header("insights.html")
p += page_hero("Raabta insights", "Think smarter. Build better. <em>Grow further.</em>", [
    "Practical ideas and perspectives on artificial intelligence, business automation, digital transformation and sustainable growth.",
    "We explore how emerging technologies can solve everyday business challenges and create new opportunities."])
p += f'''<section class="band alt">
  <div class="wrap">
    {section_head("Content categories", "What we write about.")}
    <div class="grid5">
      {"".join(f'<div class="card rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
        ("AI &amp; Automation", "Practical applications of AI, intelligent agents and business automation."),
        ("Business Growth", "Lead generation, customer acquisition, operations and digital strategy."),
        ("Technology &amp; Development", "Software engineering, integrations, web development and emerging technologies."),
        ("Digital Marketing", "SEO, paid advertising, content strategy and conversion optimization."),
        ("Branding &amp; Creative", "Brand positioning, identity, communication and digital experiences.")])}
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {section_head("Coming soon", "Our first articles.")}
    <div class="posts">
      {"".join(f'<article class="po rv"><span class="tg">{c}</span><h3>{t}</h3><span class="soon">Coming soon</span></article>' for c, t in [
        ("AI & Automation", "The hidden cost of manual business processes: what growing companies should know"),
        ("AI & Automation", "AI agents for business: practical applications beyond the hype"),
        ("Business Growth", "How to build an automated lead generation system"),
        ("Technology", "Why your business needs more than just a website"),
        ("Digital Marketing", "From digital marketing to intelligent growth: what's changing?")])}
    </div>
  </div>
</section>
<section class="band bur ctab">
  <div class="wrap rv">
    <h2 class="ctat">Stay connected.</h2>
    <p>Get practical insights, technology updates and ideas that help your business grow smarter.</p>
    <div class="nl big"><input type="email" placeholder="Your email" aria-label="Email for Raabta Insights"><button type="button">Subscribe to Raabta Insights</button></div><p class="nlm" role="status"></p>
  </div>
</section>
'''
p += footer()
pages["insights.html"] = p

# ---------------------------------------------------------------- CONTACT
def opts(lst, ph):
    return f'<option value="">{ph}</option>' + "".join(f"<option>{e(x)}</option>" for x in lst)


SERVICES = ["AI & Automation", "Digital Marketing & Lead Generation", "Web Development", "Branding & Creative", "E-commerce",
            "Custom Software Development", "Ongoing Managed Services"]
p = head("Contact Raabta – Start Your Project",
         "Connect with Raabta to discuss AI automation, marketing, development and digital growth.")
p += header("contact.html")
p += page_hero("Contact Raabta", "Every great connection <em>starts somewhere.</em>", [
    "Have an idea, a business challenge or a project that needs the right technology? Let's talk.",
    "Whether you want to implement AI, automate business processes, generate more leads or build a stronger digital presence, we would love to understand your goals."])
p += f'''<section class="band alt">
  <div class="wrap contact2">
    <form id="inquiry" novalidate>
      <h3>Tell us about your project</h3>
      <div class="r2">
        <label>Full name *<input name="name" required autocomplete="name"></label>
        <label>Work email *<input name="email" type="email" required autocomplete="email"></label>
        <label>Company name<input name="company" autocomplete="organization"></label>
        <label>Company website<input name="website" type="url" placeholder="https://"></label>
        <label>Country<select name="country">{opts(["United States", "United Kingdom", "United Arab Emirates", "Europe", "Pakistan", "Other"], "Select country")}</select></label>
        <label>Industry<select name="industry">{opts(["Recruitment & staffing", "Healthcare & medical practices", "Professional services", "E-commerce & retail", "Real estate", "SaaS & technology", "Other"], "Select industry")}</select></label>
      </div>
      <fieldset><legend>Services required</legend><div class="checks">{"".join(f'<label><input type="checkbox" name="services" value="{e(x)}"><span>{e(x)}</span></label>' for x in SERVICES)}</div></fieldset>
      <div class="r2">
        <label>Estimated budget<select name="budget">{opts(["Under $1,500", "$1,500 – $3,000", "$3,000 – $7,500", "$7,500+", "Not sure yet"], "Select budget")}</select></label>
        <label>Project timeline<select name="timeline">{opts(["As soon as possible", "Within 1 month", "1 – 3 months", "Just exploring"], "Select timeline")}</select></label>
      </div>
      <label>Tell us about your business or project *<textarea name="msg" required></textarea></label>
      <button class="btn" type="submit">Send my inquiry <span class="arr">↗</span></button>
      <div class="ok" id="ok" role="status"></div>
    </form>
    <aside class="side2">
      <div class="label">What happens next?</div>
      <ol class="next">
        <li><b>01 — We review</b>We review your requirements and understand your business needs.</li>
        <li><b>02 — We connect</b>We arrange a discovery conversation to discuss your goals.</li>
        <li><b>03 — We propose</b>We share a suitable approach, scope and commercial proposal.</li>
      </ol>
      <div class="label" style="margin-top:34px">Connect with us</div>
      <ul class="info2">
        <li><b>Email</b><span data-email>{EMAIL}</span></li>
        <li><b>Location</b>Islamabad, Pakistan</li>
        <li><b>Working with</b>USA, UK, UAE, Europe and Japan</li>
        <li><b>Social</b><a href="{LINKEDIN}">LinkedIn</a> · <a href="{INSTAGRAM}">Instagram</a></li>
      </ul>
      <div class="fcard"><h3>Not sure what you need yet?</h3><p>That's perfectly fine. Start with a conversation, and we'll help you identify the right direction.</p></div>
    </aside>
  </div>
</section>
'''
p += footer()
pages["contact.html"] = p

if __name__ == "__main__":
    import pathlib
    root = pathlib.Path(__file__).parent
    for name, html in pages.items():
        (root / name).write_text(html, encoding="utf-8")
        print("wrote", name)
