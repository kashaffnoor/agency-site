#!/usr/bin/env python3
"""Raabta website generator.

Edit the content in this file, then run:  python3 build.py
It writes the static pages (index.html, about.html, ...) next to this file.
Shared header and footer live in head(), header() and footer().
"""
from html import escape as e

SITE = "Raabta"
EMAIL = "info@raabtadigital.com"
LINKEDIN = "https://www.linkedin.com/company/raabtadigitalco/"
INSTAGRAM = "https://www.instagram.com/raabtadigital_/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61596852310862"
X_URL = "https://x.com/RaabtaDigital"
SOCIAL = [("LinkedIn", LINKEDIN, '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.3 21 14.7V21h-4v-5.6c0-1.34-.02-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V21H9z"/>'),
          ("Instagram", INSTAGRAM, '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.3"/>'),
          ("Facebook", FACEBOOK, '<path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.87.25-1.46 1.5-1.46h1.6V4.35A21 21 0 0 0 14.3 4.2c-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/>'),
          ("X", X_URL, '<path d="M17.75 3h3.07l-6.7 7.66L22 21h-6.17l-4.83-6.32L5.47 21H2.4l7.17-8.2L2 3h6.33l4.37 5.78zm-1.08 16.17h1.7L7.4 4.73H5.58z"/>')]



def social_icons(cls="soc"):
    return f'<div class="{cls}">' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="Raabta on {n}" title="{n}"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg></a>'
        for n, u, p in SOCIAL) + '</div>'


NAV = [("index.html", "Home"), ("services.html", "Services"), ("industries.html", "Industries"), ("about.html", "About")]

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="11" cy="20" r="7" fill="#65001f" '
        'stroke="#e8456f" stroke-width="2"/><circle cx="29" cy="20" r="7" fill="#fff"/><path d="M18 20h4" '
        'stroke="#e8456f" stroke-width="3" stroke-linecap="round"/></svg>')


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5P55QV4Q"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-FGYCMBEHV7');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-FGYCMBEHV7"></script>
<script src="https://analytics.ahrefs.com/analytics.js" data-key="BWIHJ7EFzvKIu9U73eZ4lg" async></script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:image" content="https://raabtadigital.com/assets/raabta-app-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=Comfortaa:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=12">
</head>
<body>
'''


def header(active):
    cur = ' aria-current="page"'
    subs = {"services.html": [(s[0] + ".html", s[1]) for s in SVC], "industries.html": [("industry-" + i[0] + ".html", i[1]) for i in IND]}
    links = ""
    for h, t in NAV:
        a = cur if h == active else ""
        if h in subs:
            sub = "".join(f'<a href="{sh}">{st}</a>' for sh, st in subs[h])
            links += (f'<div class="dd"><a class="ddt" href="{h}"{a}>{t} <span class="car" aria-hidden="true">▾</span></a>'
                      f'<div class="ddm"><a class="ddall" href="{h}">All {t.lower()} →</a>{sub}</div></div>')
        else:
            links += f'<a href="{h}"{a}>{t}</a>'
    links += f'<a href="contact.html"{cur if active == "contact.html" else ""}>Contact</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header>
  <div class="top"><span>✦ Free discovery consultation</span><span>Working with the USA, UK, UAE, Europe &amp; Japan</span></div>
  <nav class="nav" aria-label="Main">
    <a class="logo" href="index.html" aria-label="{SITE} home"><img class="rmark" src="assets/raabta-r-burgundy.png" alt="" width="305" height="223"><img class="wmimg" src="assets/raabta-wordmark-lower.png" alt="raabta" width="627" height="141"></a>
    <div class="links" id="links">{links}</div>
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
      <div><a class="logo flogo" href="index.html" aria-label="{SITE} home"><img class="rmark" src="assets/raabta-r-burgundy.png" alt="" width="305" height="223" loading="lazy"><img class="wmimg" src="assets/raabta-wordmark-lower.png" alt="raabta" width="627" height="141" loading="lazy"></a><span class="ftl">Connect. Automate. <i>Grow.</i></span>
        <p class="fp">We connect businesses to what's next through AI, technology and digital growth.</p>
        <p class="ftag">Connection is everything.</p></div>
      <div><h4>Company</h4><a href="about.html">About</a><a href="industries.html">Industries</a><a href="services.html">Services</a><a href="guides.html">Guides</a><a href="contact.html">Contact</a></div>
      <div><h4>Services</h4>{"".join(f'<a href="{s[0]}.html">{s[1]}</a>' for s in SVC[:6])}</div>
      <div><h4>Connect</h4><a href="contact.html">Contact</a><a href="mailto:{EMAIL}">{EMAIL}</a>{social_icons()}
        <h4 class="nlh">Stay connected</h4><p>Occasional ideas on AI, automation and business growth.</p>
        <div class="nl"><input type="email" placeholder="Your email" aria-label="Newsletter email"><button type="button" aria-label="Subscribe">↗</button></div><p class="nlm" role="status"></p></div>
    </div>
    <div class="copy"><span>© 2026 {SITE}. All rights reserved.</span><span>Connecting businesses worldwide.</span></div>
  </div>
</footer>
<div class="mcta" aria-label="Quick actions"><a href="index.html#audit">Free SEO audit</a><a class="on" href="contact.html">Book a call</a></div>
<script src="script.js?v=11"></script>
<script src="chatbot.js?v=2" defer></script>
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

from seo_data import SVC_SEO, IND_SEO, HUB_SEO
import json as _json


def faq_html(faqs):
    return (f'<section class="band alt"><div class="wrap">{chead("FAQ", "Questions, <em>answered.</em>")}'
            f'<div class="faq narrow">' + "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(faqs)) + '</div></div></section>\n')


def ld_script(objs):
    return '<script type="application/ld+json">' + _json.dumps(objs, ensure_ascii=False) + '</script>\n'


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": "https://raabtadigital.com/" + u} for i, (n, u) in enumerate(items)]}


# Each service gets its own page: (slug, short nav name, full title, photo, photo alt, headline, intro paragraphs,
# what's included, benefits [(title, text)], who it's for, related industry slugs)
SVC = [
    ("ai-agents-chatbots", "AI Agents &amp; Chatbots", "AI Agents &amp; Chatbots", "ai", "A robot assistant working at a laptop",
     "Assistants that answer, qualify and act, <em>around the clock.</em>",
     ["We design and build AI agents and chatbots that work from your own knowledge: your website, documents, FAQs and policies. They answer customer questions, qualify leads, book meetings and hand conversations to your team when a person is needed.",
      "Every assistant is built for your use case, connected to the tools you already use, and tested before it talks to a single customer."],
     ["Website chatbots trained on your own content", "Lead qualification and meeting booking", "WhatsApp, email and web chat assistants",
      "Internal knowledge assistants for your team (RAG)", "Customer support triage and hand-off to humans", "Multilingual assistants (English, Arabic, Japanese and more)",
      "CRM, calendar and helpdesk integrations", "Monitoring, improvement and safe guardrails"],
     [("Faster replies", "Visitors get an accurate answer in seconds, even outside office hours."),
      ("Better leads", "The assistant asks the right questions and sends your team qualified, organised inquiries."),
      ("Less repetitive work", "Common questions are handled automatically so your team can focus on real conversations.")],
     "Service businesses, clinics, agencies, e-commerce stores and SaaS companies that receive the same questions every day.",
     ["professional-services", "healthcare", "ecommerce-retail"]),
    ("business-automation", "Workflow &amp; Business Automation", "Workflow &amp; Business Automation", "automate", "A robotic automation line",
     "Connect your tools. <em>Remove the busywork.</em>",
     ["Most teams lose hours every week copying data between emails, spreadsheets and systems. We map how work moves through your business, then automate the repetitive steps so information flows on its own.",
      "We use proven platforms such as Make, Zapier, n8n and Google Apps Script, or custom code when a workflow needs it, and we document everything so your team stays in control."],
     ["Process mapping and automation roadmap", "CRM automation and data sync", "Lead capture, routing and follow-ups",
      "Document and invoice processing with AI", "Automated reports and dashboards", "Email and notification workflows",
      "Third-party API integrations", "Ongoing monitoring and maintenance"],
     [("Hours back every week", "Repetitive admin is handled automatically and consistently."),
      ("Fewer errors", "Data moves between systems without manual copy and paste."),
      ("Clear visibility", "Automated reporting shows what is happening across your business.")],
     "Growing businesses whose teams spend too much time on manual admin, data entry and follow-ups.",
     ["professional-services", "real-estate", "healthcare"]),
    ("recruitment-automation", "Recruitment Automation", "Recruitment Operations Automation", "recruit", "A recruiter interviewing a candidate",
     "Recruit faster, <em>with people in control.</em>",
     ["Recruiters should spend their time with candidates and clients, not copying CVs into a CRM. We automate the repetitive parts of your hiring workflow, from the moment an application arrives to the interview invite.",
      "Every workflow stays human-reviewed: AI prepares the work, and your recruiters approve the decisions that matter."],
     ["Candidate intake from job boards, email and forms", "CV parsing and data extraction", "Screening assistance against job requirements",
      "Recruitment CRM / ATS updates and workflows", "Interview scheduling", "Candidate communication and status updates",
      "Recruiter dashboards and reporting", "Human review at every important step"],
     [("Faster time-to-shortlist", "Candidates are organised and summarised as soon as they apply."),
      ("Cleaner data", "Your CRM stays up to date without manual entry."),
      ("Better candidate experience", "Applicants get timely updates instead of silence.")],
     "Recruitment and staffing agencies, and in-house hiring teams handling a high volume of applications.",
     ["recruitment"]),
    ("seo-aeo-geo", "SEO, AEO &amp; GEO", "SEO, AEO &amp; GEO", "seo", "Analytics graphs on a laptop screen",
     "Get found on Google <em>and in AI answers.</em>",
     ["Search is changing. Buyers still use Google, but they also ask ChatGPT, Gemini and Perplexity. We optimise your website for classic search (SEO), answer engines (AEO) and generative AI search (GEO), so your business shows up wherever people look.",
      "Our work starts with a technical audit and keyword research, then moves into on-page improvements, content and structured data, with transparent monthly reporting."],
     ["Technical SEO audit and fixes", "Keyword research and content strategy", "On-page optimisation and internal linking",
      "Structured data (schema) for rich results", "Location and service landing pages", "AI search (AEO / GEO) optimisation",
      "Google Search Console and Analytics setup", "Monthly performance reporting"],
     [("Qualified organic traffic", "Reach people already searching for what you offer."),
      ("Visibility in AI search", "Help AI assistants understand and recommend your business."),
      ("Compounding results", "Good content and a healthy site keep working month after month.")],
     "B2B companies, service providers and medical billing, technology and manufacturing businesses that want steady inbound leads.",
     ["healthcare", "saas-technology", "professional-services"]),
    ("digital-marketing", "Digital Marketing &amp; Social Media", "Digital Marketing &amp; Social Media", "social", "A person using a laptop and a smartphone",
     "Turn attention into <em>real opportunities.</em>",
     ["We plan and run marketing that brings the right people to your business: social media, content, paid campaigns and outreach, all tied to clear goals and measured every month.",
      "From a consistent social presence to Google and Meta ads and B2B lead generation, we build a growth system rather than one-off posts."],
     ["Social media strategy and management", "Content planning and creation", "Google Ads and Meta (Facebook / Instagram) ads",
      "LinkedIn content and B2B lead generation", "Email marketing and outreach sequences", "Landing pages and conversion optimisation",
      "Campaign tracking and analytics", "Monthly strategy and reporting"],
     [("Consistent presence", "A clear, regular voice across the channels your audience uses."),
      ("Measurable campaigns", "Every campaign is tracked against agreed goals."),
      ("A steadier pipeline", "Outreach and ads that keep new inquiries coming in.")],
     "Brands and service businesses that want a consistent online presence and a reliable flow of leads.",
     ["ecommerce-retail", "real-estate", "professional-services"]),
    ("branding", "Branding &amp; Creative", "Branding &amp; Creative", "brand", "A designer working on a drawing tablet",
     "A brand people <em>remember and trust.</em>",
     ["Your brand is the feeling people carry after they meet you. We shape that identity with care, from strategy and naming to logo, colour and typography, then bring it to life across every touchpoint.",
      "You receive a clear brand system and ready-to-use assets, so everything your team produces looks and sounds like you."],
     ["Brand strategy and positioning", "Logo and visual identity", "Colour palette and typography",
      "Brand guidelines", "Social media templates and creatives", "Pitch decks and company profiles",
      "Packaging and print design", "Content production and visual storytelling"],
     [("Instant recognition", "A consistent identity that stands out in a crowded market."),
      ("More trust", "A professional look that matches the quality of your work."),
      ("Faster content", "Templates and guidelines make every new piece quicker to produce.")],
     "New businesses building their identity and established companies ready for a refresh.",
     ["ecommerce-retail", "saas-technology", "real-estate"]),
    ("web-development", "Web, App &amp; SaaS Development", "Web, App &amp; SaaS Development", "web", "A modern web design workspace with desktop and laptop",
     "Websites and software <em>built to perform.</em>",
     ["Your website should do more than look good. We build fast, secure and search-friendly websites, web applications and SaaS products that communicate your value and support your business goals.",
      "From a business website to a custom dashboard or a full SaaS platform with AI built in, we handle design, development, deployment and ongoing support."],
     ["Business websites and landing pages", "Website redesign and migration", "Custom web applications and dashboards",
      "SaaS product development (MVP to scale)", "AI features and API integrations", "UI / UX design",
      "Hosting, deployment and performance optimisation", "Maintenance and site management"],
     [("Fast and reliable", "Modern builds that load quickly and rank better."),
      ("Built around you", "Custom functionality instead of forcing your business into a template."),
      ("Ready to grow", "Clean, documented code that can evolve with your business.")],
     "Businesses that need a stronger website, and founders building a software or SaaS product.",
     ["saas-technology", "professional-services", "healthcare"]),
    ("ecommerce", "E-commerce", "E-commerce Development &amp; Growth", "ecom", "Cardboard shipping boxes ready for delivery",
     "Online stores that <em>sell, ship and scale.</em>",
     ["We build and grow online stores on Shopify, WooCommerce and custom platforms, with product pages, checkout and marketing designed to turn visitors into customers.",
      "Behind the store, we automate the repetitive work: order updates, inventory sync, customer support and product content."],
     ["Shopify and WooCommerce store development", "Store design and conversion optimisation", "Product listing and content workflows",
      "Payment, shipping and marketplace integrations", "Inventory and order automation", "AI customer support for stores",
      "E-commerce SEO and ads", "Email and retention campaigns"],
     [("Higher conversion", "Clear product pages and a smooth checkout."),
      ("Less manual work", "Orders, stock and updates handled automatically."),
      ("Repeat customers", "Retention campaigns that bring buyers back.")],
     "Retail brands and product businesses selling online, or moving from offline to online.",
     ["ecommerce-retail"]),
]

IND = [
    ("recruitment", "Recruitment &amp; Staffing", "hiring", "Two people in a job interview",
     "Hire smarter. <em>Manage candidates more efficiently.</em>",
     "Recruitment teams handle large volumes of CVs, emails and interviews. Much of that work is repetitive and slows down placements. This is our featured focus.",
     ["CVs arrive through many channels and are entered by hand", "Shortlisting takes hours for every role", "Candidates wait days for updates",
      "Recruiter CRMs fall out of date"],
     ["Candidate intake automation", "CV parsing and data extraction", "Screening assistance", "Interview scheduling",
      "Candidate communication workflows", "Recruitment CRM / ATS integrations"],
     "", ["recruitment-automation", "ai-agents-chatbots", "business-automation"], True),
    ("healthcare", "Healthcare &amp; Medical Practices", "health", "A doctor working on a laptop with a stethoscope",
     "Simplify operations. <em>Improve administrative workflows.</em>",
     "Clinics, practices and medical billing companies spend a large share of their time on administration, follow-ups and paperwork rather than patients and clients.",
     ["Phone and email inquiries pile up", "Appointment reminders and follow-ups are manual", "Documents and forms need re-typing",
      "Low online visibility for local and US-wide searches"],
     ["Administrative workflow automation", "Appointment and patient communication", "Inquiry handling and lead management",
      "Document processing", "Reporting and data workflows", "Websites, SEO and digital presence"],
     "Solutions involving patient information are designed around applicable privacy and healthcare regulations.",
     ["seo-aeo-geo", "business-automation", "web-development"], False),
    ("professional-services", "Professional Services", "office", "A business team meeting around a table",
     "Spend less time on <em>repetitive operations.</em>",
     "Consultancies, legal, accounting and B2B service firms run on client communication, documents and knowledge. We help them work faster without losing the personal touch.",
     ["Client onboarding takes too many emails", "Knowledge is spread across documents and inboxes", "Lead follow-up is inconsistent",
      "Reports are prepared by hand"],
     ["Client onboarding automation", "AI knowledge assistants", "Document workflows", "CRM automation", "Lead management",
      "Email and communication workflows"],
     "", ["ai-agents-chatbots", "business-automation", "seo-aeo-geo"], False),
    ("ecommerce-retail", "E-commerce &amp; Retail", "retail", "A modern retail store interior",
     "Build better <em>customer experiences.</em>",
     "Retail and e-commerce brands compete on experience. We help them sell more online while automating orders, support and product content behind the scenes.",
     ["Low conversion from store visitors", "Repetitive customer questions", "Product content takes too long to publish",
      "Orders and inventory managed across separate tools"],
     ["Shopify and store development", "Customer support automation", "Product content workflows", "E-commerce marketing",
      "Inventory and order integrations", "Conversion optimisation"],
     "", ["ecommerce", "digital-marketing", "ai-agents-chatbots"], False),
    ("real-estate", "Real Estate", "realestate", "A modern house with a garden",
     "Connect property businesses with <em>better digital systems.</em>",
     "Agents and developers depend on fast responses and consistent follow-up. We help them capture, qualify and nurture leads automatically.",
     ["Leads from portals and ads go cold", "Follow-ups depend on memory", "Listings updated manually on many sites",
      "Weak online presence compared to competitors"],
     ["Lead capture and qualification", "Automated follow-ups", "CRM integrations", "Website development", "Property listing workflows",
      "Customer communication automation"],
     "", ["business-automation", "digital-marketing", "web-development"], False),
    ("saas-technology", "SaaS &amp; Technology", "saas", "A startup team working together on laptops",
     "Build, launch and <em>scale smarter products.</em>",
     "Technology companies need to ship quickly and grow efficiently. We support product development, AI integration and the go-to-market work around it.",
     ["Limited engineering bandwidth", "Adding AI features without a dedicated team", "Product website doesn't convert",
      "Slow, unpredictable customer acquisition"],
     ["AI integration", "Custom software development", "Product websites", "Workflow automation", "Technical consulting",
      "Digital acquisition strategies"],
     "", ["web-development", "ai-agents-chatbots", "seo-aeo-geo"], False),
]
SVC_BY = {s[0]: s for s in SVC}
IND_BY = {i[0]: i for i in IND}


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
    <p class="sub">We help businesses get found on Google and in AI search, look the part with a brand people trust, and grow with websites and AI automation that bring in real inquiries.</p>
    <div class="hbtns"><a class="btn" href="contact.html">Book a discovery call <span class="arr">↗</span></a><a class="btn line" href="#audit">Get a free SEO audit</a></div>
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
    <figure class="introimg rv"><div class="ph"><img src="assets/photos/team.webp" alt="A team collaborating around a laptop" width="900" height="506" loading="lazy"></div><figcaption><b>Strategy · Creativity · Technology</b>One connected team around your goals.</figcaption></figure>
  </div>
</section>

<section class="band blk">
  <div class="wrap">
    {chead("Our core pillars", "Three ways we move your business forward.")}
    <div class="pillars">
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/automate.webp" alt="Robotic automation line" width="900" height="564" loading="lazy"></div><span class="pn">01</span><h3>Automate</h3><p class="ps">Intelligent business systems</p><p class="pb">Give your team more time to focus on what matters.</p><p>We build AI-powered agents, automated workflows and connected business systems that reduce repetitive tasks and improve operational efficiency.</p><a class="more" href="business-automation.html">Explore AI &amp; Automation →</a></article>
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/grow.webp" alt="Analytics dashboard on a screen" width="900" height="600" loading="lazy"></div><span class="pn">02</span><h3>Grow</h3><p class="ps">Digital growth systems</p><p class="pb">Turn the right attention into real opportunities.</p><p>We combine digital marketing, lead generation, SEO, paid campaigns and conversion optimization to help businesses attract and convert customers.</p><a class="more" href="digital-marketing.html">Explore Digital Growth →</a></article>
      <article class="pillar rv"><div class="pimg"><img src="assets/photos/build.webp" alt="Developer writing code at a laptop" width="900" height="601" loading="lazy"></div><span class="pn">03</span><h3>Build</h3><p class="ps">Digital experiences &amp; technology</p><p class="pb">Build a stronger foundation for your next stage.</p><p>From high-performing websites to custom applications and distinctive brand identities, we create digital experiences that communicate value and support growth.</p><a class="more" href="web-development.html">Explore Development &amp; Branding →</a></article>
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
      <div class="row"><a class="btn" href="contact.html">Discuss your recruitment workflow <span class="arr">↗</span></a><a class="btn line" href="recruitment-automation.html">See full details</a></div>
    </div>
    <figure class="recimg rv"><div class="ph"><img src="assets/photos/recruit.webp" alt="A recruiter interviewing a candidate" width="900" height="600" loading="lazy"></div><figcaption><b>Human-reviewed</b>Your team approves every important step.</figcaption></figure>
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

<section class="band cities">
  <div class="wrap">
    {chead("Global reach", "Different markets. One connected approach.", "We collaborate remotely with ambitious businesses across the United States, United Kingdom, United Arab Emirates, Europe and Japan.")}
    <div class="citygrid">
      <figure class="city rv c1"><img src="assets/photos/nyc.webp" alt="New York skyline at night" width="700" height="346" loading="lazy"><figcaption><b>United States</b>New York · San Francisco · Chicago</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/london.webp" alt="London skyline at night" width="700" height="467" loading="lazy"><figcaption><b>United Kingdom &amp; Europe</b>London · Berlin · Amsterdam</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/dubai.webp" alt="Dubai skyline at night" width="700" height="467" loading="lazy"><figcaption><b>United Arab Emirates</b>Dubai · Abu Dhabi</figcaption></figure>
      <figure class="city rv"><img src="assets/photos/tokyo.webp" alt="Tokyo skyline at night" width="700" height="933" loading="lazy"><figcaption><b>Japan</b>Tokyo · Nagoya</figcaption></figure>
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
      </div>
    </div>
    <div class="fq flip rv">
      <div class="fqimg"><img src="assets/minahil-cutout.webp" alt="Minahil Noor, Co-Founder of Raabta" width="847" height="1100" loading="lazy"></div>
      <div class="fqt">
        <span class="qm" aria-hidden="true">“</span>
        <blockquote>A brand is the feeling people carry after they meet you. We shape that identity with care, then produce content that tells the same clear story everywhere your audience looks.</blockquote>
        <p class="fname">Minahil Noor</p><p class="frole">Co-Founder · Branding, Identity &amp; Production</p>
      </div>
    </div>
  </div>
</section>
<section class="band audit" id="audit">
  <div class="wrap agrid2">
    <div class="rv">
      <div class="label">Free website &amp; SEO audit</div>
      <h2>Find out why customers <em>aren&#39;t finding you.</em></h2>
      <p class="lead">Send us your website. We&#39;ll check how you show up on Google, Google Maps and in AI answers like ChatGPT, and email you the top fixes we find, free and with no obligation.</p>
      <ul class="ticks"><li>Speed and mobile check</li><li>Google and Maps visibility</li><li>AI search (ChatGPT) visibility</li><li>Your 3 highest-impact fixes</li></ul>
    </div>
    <form class="qform rv" id="auditform" action="contact.php" method="post" novalidate>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input name="hp_website" tabindex="-1" autocomplete="off"></label></div>
      <input type="hidden" name="ts" value=""><input type="hidden" name="services" value="Free website &amp; SEO audit">
      <label>Your website *<input name="website" type="url" required placeholder="https://yourbusiness.com"></label>
      <label>Your name *<input name="name" required autocomplete="name"></label>
      <label>Email *<input name="email" type="email" required autocomplete="email"></label>
      <button class="btn" type="submit">Get my free audit <span class="arr">↗</span></button>
      <div class="ok" role="status"></div>
    </form>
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
       "areaServed": ["US", "GB", "AE", "EU", "JP"], "sameAs": [LINKEDIN, INSTAGRAM, FACEBOOK, X_URL],
       "founder": [{"@type": "Person", "name": "Kashaf Noor"}, {"@type": "Person", "name": "Minahil Noor"}]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
          {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
home += footer('<script src="globe.js"></script>\n<script type="application/ld+json">' + json.dumps(ld) + '</script>\n')
pages["index.html"] = home

# ---------------------------------------------------------------- ABOUT
p = head("About Raabta – Our Vision, Mission & Founders",
         "Meet Raabta, an AI-first agency connecting business strategy, technology and digital growth, founded by Kashaf Noor and Minahil Noor.")
p += header("about.html")
VALS = [("Connection", "Strong relationships create stronger outcomes.", '<circle cx="7" cy="12" r="4"/><circle cx="17" cy="12" r="4"/><path d="M11 12h2"/>'),
        ("Innovation", "We keep exploring better ways to solve problems.", '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>'),
        ("Integrity", "Transparency and accountability guide our work.", '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
        ("Execution", "Ideas matter, but implementation makes the difference.", '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
        ("Growth", "We build long-term value, not short-term noise.", '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>')]
p += f'''<section class="ahero2">
  <div class="ahbg" aria-hidden="true"><img src="assets/photos/team.webp" alt=""></div>
  <div class="wrap agrid">
    <div>
      <div class="label">About Raabta</div>
      <h1 class="ph1">Built on connection. <em>Driven by innovation.</em></h1>
      <div class="plead"><p>Raabta is an AI-first digital agency bringing together intelligent technology, creative thinking and business strategy.</p>
        <p>We help businesses move forward by connecting the right tools, people and processes, and building solutions that create real business value.</p></div>
      <div class="row"><a class="btn" href="contact.html">Work with us <span class="arr">↗</span></a><a class="btn line" href="#founders">Meet the founders</a></div>
    </div>
    <figure class="alogo"><img src="assets/brand/raabta-logo-tagline-white.png" alt="Raabta logo: Connect. Automate. Grow." width="1063" height="287"><figcaption>Raabta means <i>connection</i>.</figcaption></figure>
  </div>
</section>

<section class="band alt">
  <div class="wrap story2">
    <div class="collage rv">
      <img class="c1" src="assets/photos/office.webp" alt="A business team meeting around a table" loading="lazy">
      <img class="c2" src="assets/photos/build.webp" alt="A developer writing code" loading="lazy">
      <span class="ctag">Strategy · Creativity · Technology</span>
    </div>
    <div class="rv">
      <div class="label">Our story</div>
      <h2>Why we created <em>Raabta.</em></h2>
      <div class="prose">
        <p>Customers expect better experiences, teams need more efficient processes, and technology creates new opportunities every day.</p>
        <p>But adopting it isn't simple. Businesses juggle separate agencies, tools and freelancers, and growth gets complicated.</p>
        <p class="hl">We created Raabta to bring these capabilities together under one connected approach: two founders, complementary expertise and one shared ambition.</p>
      </div>
    </div>
  </div>
</section>

<section class="band blk">
  <div class="wrap">
    {chead("What we connect", "Business. Technology. <em>People.</em>", "Every project sits where these three meet. That's where real results happen.")}
    <div class="conn rv" aria-hidden="true">
      <svg viewBox="0 0 900 360">
        <defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="#65001f"/><stop offset="1" stop-color="#e8456f"/></linearGradient></defs>
        <g class="lines" stroke="url(#lg)" stroke-width="2" fill="none">
          <path id="l1" d="M150 90 L450 180"/><path id="l2" d="M750 90 L450 180"/><path id="l3" d="M450 330 L450 180"/>
          <path d="M150 90 L750 90" stroke-dasharray="4 8" stroke-opacity=".5"/><path d="M150 90 L450 330" stroke-dasharray="4 8" stroke-opacity=".5"/><path d="M750 90 L450 330" stroke-dasharray="4 8" stroke-opacity=".5"/>
        </g>
        <g fill="#fff"><circle r="4"><animateMotion dur="2.4s" repeatCount="indefinite"><mpath href="#l1"/></animateMotion></circle>
          <circle r="4"><animateMotion dur="2.4s" begin=".8s" repeatCount="indefinite"><mpath href="#l2"/></animateMotion></circle>
          <circle r="4"><animateMotion dur="2.4s" begin="1.6s" repeatCount="indefinite"><mpath href="#l3"/></animateMotion></circle></g>
        <circle class="pulse" cx="450" cy="180" r="58" fill="none" stroke="#e8456f"/>
        <circle cx="450" cy="180" r="52" fill="#141316" stroke="#e8456f" stroke-width="2"/>
        <image href="assets/raabta-r-burgundy.png" x="414" y="154" width="72" height="53"/>
        <g font-family="Plus Jakarta Sans, sans-serif" font-size="20" font-weight="600" fill="#fff" text-anchor="middle">
          <circle cx="150" cy="90" r="12" fill="#65001f" stroke="#e8456f" stroke-width="2"/><text x="150" y="55">Business</text>
          <circle cx="750" cy="90" r="12" fill="#65001f" stroke="#e8456f" stroke-width="2"/><text x="750" y="55">Technology</text>
          <circle cx="450" cy="330" r="12" fill="#65001f" stroke="#e8456f" stroke-width="2"/><text x="560" y="337">People</text>
        </g>
      </svg>
    </div>
  </div>
</section>

<section class="mv2" style="--bg-img:url(assets/photos/nyc.webp)">
  <div class="wrap mvbox rv">
    <span class="mvicon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg></span>
    <div class="label">Our mission</div>
    <p class="mvt">To make AI, automation and effective digital solutions <em>accessible, practical and valuable</em> for businesses worldwide.</p>
  </div>
</section>
<section class="mv2 v" style="--bg-img:url(assets/photos/tokyo.webp)">
  <div class="wrap mvbox rv">
    <span class="mvicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg></span>
    <div class="label">Our vision</div>
    <p class="mvt">To become a trusted global technology and growth partner, helping businesses build more <em>intelligent, connected and sustainable</em> operations.</p>
  </div>
</section>

<section class="band alt" id="founders">
  <div class="wrap">
    {chead("Meet the founders", "Two perspectives. <em>One shared vision.</em>", "Equal co-founders with complementary strengths: technology and strategy, brand and growth.")}
    <div class="fcards">
      <article class="fcard2 rv">
        <div class="fcimg"><img src="assets/kashaf-cutout.webp" alt="Kashaf Noor, Co-Founder of Raabta" loading="lazy"><span class="fcnum">01</span></div>
        <div class="fcb"><h3>Kashaf Noor</h3><p class="fspec">Co-Founder · Business Strategy, AI &amp; Technology</p>
          <p>Kashaf brings experience across AI, robotics, intelligent systems, digital growth and business operations. Her focus is business strategy, partnerships and technology-led solutions that connect innovation with real business needs.</p>
          <div class="chips"><span>Business Strategy</span><span>AI &amp; Automation</span><span>Partnerships</span><span>Growth</span></div>
          <a class="more" href="https://www.linkedin.com/in/kashaf-noor-/" target="_blank" rel="noopener">Connect on LinkedIn →</a></div>
      </article>
      <article class="fcard2 rv">
        <div class="fcimg"><img src="assets/minahil-cutout.webp" alt="Minahil Noor, Co-Founder of Raabta" loading="lazy"><span class="fcnum">02</span></div>
        <div class="fcb"><h3>Minahil Noor</h3><p class="fspec">Co-Founder · Brand &amp; Growth</p>
          <p>Minahil brings experience in social media management and content strategy, helping brands communicate clearly, build meaningful audience connections and strengthen their digital presence.</p>
          <div class="chips"><span>Social Media Strategy</span><span>Content Strategy</span><span>Brand Communication</span><span>Digital Growth</span></div>
          <a class="more" href="https://www.linkedin.com/in/minahilnoorr/" target="_blank" rel="noopener">Connect on LinkedIn →</a></div>
      </article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    {chead("Our approach", "How we work with <em>every business.</em>")}
    <div class="flow rv">
      <div class="track" aria-hidden="true"><b></b><i></i></div>
      <div class="steps">
      {"".join(f'<div class="st" style="--i:{i}"><span class="node" aria-hidden="true"></span><em>0{i+1}</em><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Understand before building", "Every solution starts with understanding the problem."),
        ("Technology with purpose", "We choose tools for business value, not trends."),
        ("People remain central", "Automation should empower people, not replace the judgment that matters."),
        ("Partnership beyond delivery", "Transparency, communication and continuous improvement.")]))}
      </div>
    </div>
  </div>
</section>

<section class="band blk">
  <div class="wrap">
    {chead("Our values", "What guides <em>our work.</em>")}
    <div class="vals2">{"".join(f'<div class="v2 rv"><span class="vic"><svg viewBox="0 0 24 24">{ic}</svg></span><h3>{t}</h3><p>{d}</p></div>' for t, d, ic in VALS)}</div>
  </div>
</section>

<section class="belief" style="--bg-img:url(assets/photos/london.webp)">
  <div class="wrap rv">
    <span class="qm" aria-hidden="true">“</span>
    <p class="big-q">Great businesses are built through <em>great connections.</em></p>
    <p>Between ideas and execution. Between technology and people. Between businesses and their customers. That's what Raabta stands for.</p>
  </div>
</section>
'''
p += cta_band("Let's build something together.", "Tell us where you want your business to go, and we'll help you find the right way to get there.",
              ("contact.html", "Start a conversation"), ("services.html", "Explore our services"))
p += footer()
pages["about.html"] = p

# ---------------------------------------------------------------- SERVICES


def svc_card(s):
    slug, nm, _, img, alt = s[:5]
    return (f'<a class="icard rv" href="{slug}.html"><div class="icimg"><img src="assets/photos/{img}.webp" alt="{alt}" loading="lazy"></div>'
            f'<div class="icb"><h3>{nm}</h3><p>{s[5].replace("<em>", "").replace("</em>", "")}</p><span class="more">Learn more →</span></div></a>')


def ind_card(i):
    slug, nm, img, alt, hl, intro = i[:6]
    return (f'<a class="icard rv" href="industry-{slug}.html"><div class="icimg"><img src="assets/photos/{img}.webp" alt="{alt}" loading="lazy">'
            f'{"<span class=badge2>Featured focus</span>" if i[-1] else ""}</div>'
            f'<div class="icb"><h3>{nm}</h3><p>{hl.replace("<em>", "").replace("</em>", "")}</p><span class="more">Explore →</span></div></a>')


def detail_hero(label, title, img, alt, intro, crumb):
    paras = "".join(f"<p>{x}</p>" for x in intro)
    return f'''<section class="dhero">
  <div class="wrap dgrid">
    <div>
      <p class="crumb"><a href="index.html">Home</a> / <a href="{crumb[0]}">{crumb[1]}</a></p>
      <h1 class="label">{label}</h1>
      <h2 class="ph1">{title}</h2>
      <div class="plead">{paras}</div>
      <div class="row"><a class="btn" href="contact.html">Book a discovery call <span class="arr">↗</span></a></div>
    </div>
    <figure class="dimg"><img src="assets/photos/{img}.webp" alt="{alt}" width="1400" height="933"></figure>
  </div>
</section>
'''


# services overview
p = head("AI Automation, Marketing & Development Services | Raabta",
         "AI agents and chatbots, business automation, recruitment automation, SEO, digital marketing, branding, web and SaaS development, and e-commerce.")
p += header("services.html")
p += page_hero("Services", "Solutions that connect <em>every part</em> of your business.", [
    "From customer acquisition to internal operations, we help businesses connect their strategy, people and technology through practical digital solutions.",
    "Choose a service to see exactly what's included."])
p += f'<section class="band alt"><div class="wrap"><div class="icards">{"".join(svc_card(s) for s in SVC)}</div></div></section>\n'
p += f'''<section class="band" id="managed">
  <div class="wrap feature">
    <div class="rv"><div class="label">Managed services · across every service</div><h2>Your technology partner beyond launch.</h2>
      <p class="lead">Technology needs continuous improvement. We manage, monitor and optimise your automations, campaigns, websites and business systems so they keep delivering value every month.</p>
      <a class="btn" href="contact.html">Discuss a managed solution <span class="arr">↗</span></a></div>
    <div class="fcard rv"><h3>Ongoing support includes</h3>{items(["AI system monitoring", "Workflow maintenance", "Technical support", "Campaign management", "Performance reporting", "Continuous optimisation"])}</div>
  </div>
</section>
'''
p += cta_band("Not sure where to start?", "Tell us about your business and we'll recommend the right mix of automation, growth and build work.",
              ("contact.html", "Book a discovery call"), ("industries.html", "See industries we serve"))
p += footer()
pages["services.html"] = p

STEPS = [("Discover", "We learn how your business works today and what you want to achieve."),
         ("Plan", "We agree the scope, deliverables and timeline in a clear proposal."),
         ("Build", "We design, build and test, with regular check-ins along the way."),
         ("Launch &amp; improve", "We launch, measure results and keep improving.")]

for s in SVC:
    slug, nm, full, img, alt, hl, intro, incl, ben, who, rel = s
    plain = full.replace("&amp;", "&")
    sd = SVC_SEO[slug]
    p = head(sd["title"], sd["desc"])
    p += header("services.html")
    p += detail_hero(full, hl, img, alt, intro, ("services.html", "Services"))
    p += f'''<section class="band alt">
  <div class="wrap split">
    <div class="rv"><div class="label">What's included</div><h2>Everything you need, <em>nothing you don't.</em></h2>
      <p class="lead">Every engagement is scoped to your goals. These are the building blocks we combine for you.</p></div>
    <ol class="autolist rv">{"".join(f'<li><span>{i+1:02d}</span>{x}</li>' for i, x in enumerate(incl))}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {chead("The value", "What it changes for your business.")}
    <div class="grid3">{"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(ben))}</div>
    <p class="whofor rv"><b>Who it's for:</b> {who}</p>
  </div>
</section>
<section class="band blk">
  <div class="wrap">
    {chead("How it works", "From first call to <em>real results.</em>")}
    <div class="grid4">{"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))}</div>
  </div>
</section>
{faq_html(sd["faqs"])}<section class="band">
  <div class="wrap">
    {chead("Industries", "Where this works best.")}
    <div class="icards three">{"".join(ind_card(IND_BY[r]) for r in rel)}</div>
  </div>
</section>
'''
    p += cta_band(f"Let's talk about {nm.lower() if not nm.startswith(('AI', 'SEO')) else nm}.",
                  "Book a free discovery call. We'll understand your goals and send a custom proposal, with no fixed packages and no pressure.",
                  ("contact.html", "Book a discovery call"), ("services.html", "All services"))
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": full.replace("&amp;", "&"), "serviceType": sd["service"],
              "description": sd["desc"], "url": f"https://raabtadigital.com/{slug}",
              "provider": {"@type": "Organization", "name": "Raabta", "url": "https://raabtadigital.com/"},
              "areaServed": ["United States", "United Kingdom", "United Arab Emirates", "Europe", "Japan"]}
    p += footer(ld_script([svc_ld, faq_ld(sd["faqs"]), crumbs_ld([("Home", ""), ("Services", "services"), (full.replace("&amp;", "&"), slug)])]))
    pages[f"{slug}.html"] = p

# ---------------------------------------------------------------- INDUSTRIES
p = head("Industries We Serve | Raabta",
         "AI automation and digital growth for recruitment, healthcare, professional services, e-commerce, real estate and SaaS.")
p += header("industries.html")
p += page_hero("Industries we serve", "Intelligent solutions for businesses that want to <em>move forward.</em>", [
    "Every industry has different challenges. We help businesses identify where AI, automation and digital technology can make a meaningful difference.",
    "Choose your industry to see the problems we solve and how."])
p += f'<section class="band alt"><div class="wrap"><div class="icards">{"".join(ind_card(i) for i in IND)}</div></div></section>\n'
p += cta_band("Your industry has unique opportunities. Let's identify yours.", "Share how your business runs today and we'll show you where automation and digital growth can help first.",
              ("contact.html", "Discuss your business"))
p += footer()
pages["industries.html"] = p

for i in IND:
    slug, nm, img, alt, hl, intro, pains, sols, note, rel, feat = i
    plain = nm.replace("&amp;", "&")
    idd = IND_SEO[slug]
    p = head(idd["title"], idd["desc"])
    p += header("industries.html")
    p += detail_hero(("Featured focus · " if feat else "Industry · ") + nm, hl, img, alt, [intro], ("industries.html", "Industries"))
    p += f'''<section class="band alt">
  <div class="wrap pains">
    <div class="rv"><div class="label">Common challenges</div><h2>Sound familiar?</h2>
      <ul class="xlist">{"".join(f"<li>{x}</li>" for x in pains)}</ul></div>
    <div class="rv"><div class="label">How we help</div><h2>What we build for you.</h2>
      <ol class="autolist one">{"".join(f'<li><span>{k+1:02d}</span>{x}</li>' for k, x in enumerate(sols))}</ol>
      {f'<p class="autonote">{note}</p>' if note else ''}</div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {chead("Related services", "The services behind it.")}
    <div class="icards three">{"".join(svc_card(SVC_BY[r]) for r in rel)}</div>
  </div>
</section>
'''
    p += faq_html(idd["faqs"])
    p += cta_band(f"Let's find your first quick win.", "Tell us how your team works today. We'll suggest where automation and digital growth can help first.",
                  ("contact.html", "Discuss your business"), ("industries.html", "All industries"))
    p += footer(ld_script([faq_ld(idd["faqs"]), crumbs_ld([("Home", ""), ("Industries", "industries"), (plain, f"industry-{slug}")])]))
    pages[f"industry-{slug}.html"] = p


# ---------------------------------------------------------------- CONTACT
def opts(lst, ph):
    return f'<option value="">{ph}</option>' + "".join(f"<option>{e(x)}</option>" for x in lst)


SERVICES = [s[1].replace("&amp;", "&") for s in SVC] + ["Ongoing managed services"]
p = head("Contact Raabta – Start Your Project",
         "Connect with Raabta to discuss AI automation, marketing, development and digital growth.")
p += header("contact.html")
p += page_hero("Contact us", "Every great connection <em>starts somewhere.</em>", [
    "Have an idea, a business challenge or a project that needs the right technology? Let's talk.",
    "Write to us directly or send the form, and we'll reply within one business day."])
p += f'''<section class="band alt">
  <div class="wrap contact3">
    <aside class="ccard rv">
      <div class="cctop"><img src="assets/raabta-r-burgundy.png" alt="" width="305" height="223"><div><b>RAABTA</b><span>Connect. Automate. <i>Grow.</i></span></div></div>
      <ul class="ccl">
        <li><span class="cci" aria-hidden="true">✉</span><div><small>Email</small><a href="mailto:{EMAIL}" data-email>{EMAIL}</a></div><button type="button" class="copy" data-copy="{EMAIL}">Copy</button></li>
        <li><span class="cci" aria-hidden="true">⌖</span><div><small>Headquarters</small>Islamabad, Pakistan</div></li>
        <li><span class="cci" aria-hidden="true">◎</span><div><small>Working with</small>USA, UK, UAE, Europe &amp; Japan</div></li>
        <li><span class="cci" aria-hidden="true">◷</span><div><small>Response time</small>Within one business day · calls in your time zone</div></li>
      </ul>
      <div class="ccbtns"><a class="btn" href="mailto:{EMAIL}">Email us <span class="arr">↗</span></a></div>
      <div class="ccsoc"><small>Follow Raabta</small>{social_icons("soc big")}</div>
      <div class="ccnext"><div class="label">What happens next?</div>
        <ol class="next">
          <li><b>01 — We review</b>We read your message and understand your needs.</li>
          <li><b>02 — We connect</b>We arrange a free discovery call.</li>
          <li><b>03 — We propose</b>You receive a clear scope and custom proposal.</li>
        </ol></div>
    </aside>
    <form id="inquiry" action="contact.php" method="post" novalidate>
      <h3>Tell us about your project</h3>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input name="hp_website" tabindex="-1" autocomplete="off"></label></div>
      <input type="hidden" name="ts" value="">
      <div class="r2">
        <label>Full name *<input name="name" required autocomplete="name"></label>
        <label>Work email *<input name="email" type="email" required autocomplete="email"></label>
        <label>Company name<input name="company" autocomplete="organization"></label>
        <label>Company website<input name="website" type="url" placeholder="https://"></label>
        <label>Country<select name="country">{opts(["United States", "United Kingdom", "United Arab Emirates", "Europe", "Japan", "Pakistan", "Other"], "Select country")}</select></label>
        <label>Industry<select name="industry">{opts([i[1].replace("&amp;", "&") for i in IND] + ["Other"], "Select industry")}</select></label>
      </div>
      <fieldset><legend>Services required</legend><div class="checks">{"".join(f'<label><input type="checkbox" name="services" value="{e(x)}"><span>{e(x)}</span></label>' for x in SERVICES)}</div></fieldset>
      <label>Project timeline<select name="timeline">{opts(["As soon as possible", "Within 1 month", "1 – 3 months", "Just exploring"], "Select timeline")}</select></label>
      <label>Tell us about your business or project *<textarea name="msg" required></textarea></label>
      <button class="btn" id="sendbtn" type="submit">Send my inquiry <span class="arr">↗</span></button>
      <div class="ok" id="ok" role="status"></div>
    </form>
  </div>
</section>
'''
p += footer()
pages["contact.html"] = p


# ---------------------------------------------------------------- LOCATIONS + GUIDES (SEO / AEO / GEO)
from growth_data import LOCATIONS, GUIDES, AUTHOR, PUBLISHED
LOC_BY = {l["slug"]: l for l in LOCATIONS}
GUIDE_BY = {g["slug"]: g for g in GUIDES}
ORG_REF = {"@type": "Organization", "name": "Raabta", "url": "https://raabtadigital.com/",
           "logo": {"@type": "ImageObject", "url": "https://raabtadigital.com/assets/email/raabta-logo-email.png"}}


def link_card(href, title, text, kicker):
    return (f'<a class="lcard rv" href="{href}"><span class="lk">{kicker}</span><h3>{title}</h3>'
            f'<p>{text}</p><span class="more">Read more →</span></a>')


def guide_card(g):
    return link_card(f'{g["slug"]}.html', e(g["h1"]), e(g["desc"]), "Guide")


def loc_card(l):
    return link_card(f'{l["slug"]}.html', f'Recruitment automation in the {l["short"]}', e(l["desc"]), l["country"])


REC = SVC_BY["recruitment-automation"]
for l in LOCATIONS:
    p = head(l["title"], l["desc"])
    p += header("services.html")
    p += detail_hero(f'Recruitment automation · {l["country"]}', l["headline"], l["img"], l["alt"], l["intro"],
                     ("recruitment-automation.html", "Recruitment Automation"))
    p += f"""<section class="band">
  <div class="wrap">
    {chead(f"Why {l['short']} agencies automate", "Where the hours <em>actually go.</em>")}
    <div class="grid3">{"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(l["context"]))}</div>
  </div>
</section>
<section class="band alt">
  <div class="wrap split">
    <div class="rv"><div class="label">What we automate</div><h2>From application to <em>interview booked.</em></h2>
      <p class="lead">{l["hours"]}</p></div>
    <ol class="autolist rv">{"".join(f'<li><span>{i+1:02d}</span>{x}</li>' for i, x in enumerate(REC[7]))}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap"><div class="note rv"><div class="label">Data &amp; compliance</div><p>{e(l["compliance"])}</p></div></div>
</section>
{faq_html(l["faqs"])}<section class="band">
  <div class="wrap">
    {chead("Learn more", "Guides for <em>recruitment teams.</em>")}
    <div class="lcards">{guide_card(GUIDE_BY["ai-cv-screening-guide"])}{guide_card(GUIDE_BY["recruitment-automation-guide"])}{"".join(loc_card(o) for o in LOCATIONS if o is not l)}</div>
  </div>
</section>
"""
    p += cta_band(f"Running a recruitment agency in the {l['short']}?",
                  "Book a free discovery call. We'll look at your current workflow and show you what to automate first, with a custom proposal and no fixed packages.",
                  ("contact.html", "Book a discovery call"), ("recruitment-automation.html", "Recruitment automation"))
    svc = {"@context": "https://schema.org", "@type": "Service", "name": f"Recruitment automation for {l['country']} agencies",
           "serviceType": "Recruitment automation", "description": l["desc"], "url": f"https://raabtadigital.com/{l['slug']}",
           "provider": ORG_REF, "areaServed": {"@type": "Country", "name": l["country"]},
           "audience": {"@type": "BusinessAudience", "audienceType": "Recruitment and staffing agencies"}}
    p += footer(ld_script([svc, faq_ld(l["faqs"]), crumbs_ld([("Home", ""), ("Services", "services"),
                ("Recruitment Automation", "recruitment-automation"), (f"{l['short']}", l["slug"])])]))
    pages[f'{l["slug"]}.html'] = p


def guide_body(g):
    out, toc = "", []
    for i, sec in enumerate(g["sections"]):
        h, paras = sec[0], sec[1]
        lst = sec[2] if len(sec) > 2 else []
        sid = f"s{i+1}"
        toc.append(f'<li><a href="#{sid}">{e(h)}</a></li>')
        out += f'<h2 id="{sid}">{e(h)}</h2>' + "".join(f"<p>{e(x)}</p>" for x in paras)
        if lst:
            tag = "ol" if "step" in h.lower() else "ul"
            out += f"<{tag}>" + "".join(f"<li>{e(x)}</li>" for x in lst) + f"</{tag}>"
    return "<ol>" + "".join(toc) + "</ol>", out


for g in GUIDES:
    toc, body = guide_body(g)
    p = head(g["title"], g["desc"])
    p += header("")
    p += f"""<section class="band gdhero">
  <div class="wrap gwrap">
    <p class="crumb"><a href="index.html">Home</a> / <a href="guides.html">Guides</a></p>
    <h1 class="gh1">{e(g["h1"])}</h1>
    <p class="gmeta">By <a href="about.html">{AUTHOR["name"]}</a>, {AUTHOR["role"]} · <time datetime="{PUBLISHED}">11 December 2026</time></p>
    <figure class="gimg"><img src="assets/photos/{g["img"]}.webp" alt="{g["alt"]}" width="1400" height="933"></figure>
  </div>
</section>
<section class="band alt gbody">
  <div class="wrap gwrap">
    <div class="tldr" id="answer"><b>Short answer</b><p>{e(g["tldr"])}</p></div>
    <nav class="toc" aria-label="On this page"><b>On this page</b>{toc}</nav>
    <article class="prose">{body}</article>
  </div>
</section>
{faq_html(g["faqs"])}<section class="band">
  <div class="wrap">
    {chead("Keep reading", "Related <em>pages.</em>")}
    <div class="lcards">{"".join(guide_card(GUIDE_BY[r]) if r in GUIDE_BY else (loc_card(LOC_BY[r]) if r in LOC_BY else (link_card(f"{r}.html", SVC_BY[r][2], e(SVC_SEO[r]["desc"]), "Service") if r in SVC_BY else link_card(f"{r}.html", IND_BY[r.replace("industry-", "")][1], e(IND_SEO[r.replace("industry-", "")]["desc"]), "Industry"))) for r in g["related"])}</div>
  </div>
</section>
"""
    p += cta_band("Want this done for your business?", "Book a free discovery call and we'll show you where to start.",
                  ("contact.html", "Book a discovery call"), ("services.html", "Explore services"))
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
           "image": f"https://raabtadigital.com/assets/photos/{g['img']}.jpg", "datePublished": PUBLISHED, "dateModified": PUBLISHED,
           "author": {"@type": "Person", "name": AUTHOR["name"], "jobTitle": AUTHOR["role"], "url": AUTHOR["url"], "sameAs": AUTHOR["sameAs"]},
           "publisher": ORG_REF, "mainEntityOfPage": f"https://raabtadigital.com/{g['slug']}"}
    p += footer(ld_script([art, faq_ld(g["faqs"]), crumbs_ld([("Home", ""), ("Guides", "guides"), (g["h1"], g["slug"])])]))
    pages[f'{g["slug"]}.html'] = p

# guides hub
p = head("Guides on AI Automation, Recruitment & AI Search | Raabta",
         "Practical guides from Raabta on recruitment automation, AI CV screening, AI agents and chatbots, and AEO/GEO for AI search.")
p += header("")
p += page_hero("Guides", "Practical answers on <em>AI and automation.</em>", [
    "Plain-English guides written by the Raabta team, for business owners and recruitment teams deciding what to automate."])
p += f'<section class="band alt"><div class="wrap"><div class="lcards">{"".join(guide_card(g) for g in GUIDES)}</div></div></section>\n'
p += f'<section class="band"><div class="wrap">{chead("By region", "Recruitment automation <em>near you.</em>")}<div class="lcards">{"".join(loc_card(l) for l in LOCATIONS)}</div></div></section>\n'
p += cta_band("Have a question we haven't answered?", "Ask us directly. We reply within one business day.", ("contact.html", "Contact us"))
hub = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Raabta Guides", "url": "https://raabtadigital.com/guides",
       "mainEntity": {"@type": "ItemList", "itemListElement": [
           {"@type": "ListItem", "position": i + 1, "url": f"https://raabtadigital.com/{g['slug']}", "name": g["h1"]} for i, g in enumerate(GUIDES)]}}
p += footer(ld_script([hub]))
pages["guides.html"] = p

# link the recruitment service page to its regional pages and guides
_rec_links = (f'<section class="band"><div class="wrap">{chead("By region", "Recruitment automation in the <em>UK, UAE and USA.</em>")}'
              f'<div class="lcards">{"".join(loc_card(l) for l in LOCATIONS)}{guide_card(GUIDE_BY["ai-cv-screening-guide"])}{guide_card(GUIDE_BY["recruitment-automation-guide"])}</div></div></section>\n')
for _k in ("recruitment-automation.html", "industry-recruitment.html"):
    pages[_k] = pages[_k].replace('<section class="band bur ctab">', _rec_links + '<section class="band bur ctab">', 1)
_seo_links = (f'<section class="band"><div class="wrap">{chead("Guide", "New to <em>AEO and GEO?</em>")}'
              f'<div class="lcards">{guide_card(GUIDE_BY["what-is-aeo-geo"])}</div></div></section>\n')
pages["seo-aeo-geo.html"] = pages["seo-aeo-geo.html"].replace('<section class="band bur ctab">', _seo_links + '<section class="band bur ctab">', 1)
_ai_links = (f'<section class="band"><div class="wrap">{chead("Guide", "Chatbot or <em>AI agent?</em>")}'
             f'<div class="lcards">{guide_card(GUIDE_BY["ai-agent-vs-chatbot"])}</div></div></section>\n')
pages["ai-agents-chatbots.html"] = pages["ai-agents-chatbots.html"].replace('<section class="band bur ctab">', _ai_links + '<section class="band bur ctab">', 1)


# ---------------------------------------------------------------- MARKET PAGES (Pakistan + medical billing)
from growth_data import MARKETS, PROOF
MKT_BY = {m["slug"]: m for m in MARKETS}


def mkt_card(m):
    return link_card(f'{m["slug"]}.html', m["label"], e(m["desc"]), "Service")


def any_card(r):
    if r in GUIDE_BY: return guide_card(GUIDE_BY[r])
    if r in MKT_BY: return mkt_card(MKT_BY[r])
    if r in LOC_BY: return loc_card(LOC_BY[r])
    if r in SVC_BY: return link_card(f"{r}.html", SVC_BY[r][2], e(SVC_SEO[r]["desc"]), "Service")
    k = r.replace("industry-", "")
    return link_card(f"{r}.html", IND_BY[k][1], e(IND_SEO[k]["desc"]), "Industry")


for m in MARKETS:
    parent = SVC_BY[m["svc"]]
    p = head(m["title"], m["desc"])
    p += header("services.html")
    p += detail_hero(m["label"], m["headline"], m["img"], m["alt"], m["intro"], (f'{m["svc"]}.html', parent[2]))
    proof = "".join(f'<div class="card rv"><span class="cn">{PROOF[k][1]}</span><h3>{PROOF[k][0]}</h3><p>{PROOF[k][2]}</p></div>' for k in m["proof"])
    p += f"""<section class="band">
  <div class="wrap">
    {chead("Local insight", m["context_title"])}
    <div class="grid3">{"".join(f'<div class="card rv"><span class="cn">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(m["context"]))}</div>
  </div>
</section>
<section class="band alt">
  <div class="wrap split">
    <div class="rv"><div class="label">What we do</div><h2>{parent[2]}, <em>done properly.</em></h2>
      <p class="lead">{parent[9]}</p></div>
    <ol class="autolist rv">{"".join(f'<li><span>{i+1:02d}</span>{x}</li>' for i, x in enumerate(parent[7]))}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap"><div class="note rv"><div class="label">{m["note"][0]}</div><p>{e(m["note"][1])}</p></div></div>
</section>
<section class="band alt">
  <div class="wrap">
    {chead("Work with us", "Companies we <em>work with.</em>", "Shown with their permission.")}
    <div class="grid3">{proof}</div>
  </div>
</section>
{faq_html(m["faqs"])}<section class="band">
  <div class="wrap">
    {chead("Keep reading", "Related <em>pages.</em>")}
    <div class="lcards">{"".join(any_card(r) for r in m["related"])}</div>
  </div>
</section>
"""
    p += cta_band(m["cta"], "Book a free discovery call. We'll review where you stand today and send a custom proposal, with no fixed packages.",
                  ("contact.html", "Book a discovery call"), (f'{m["svc"]}.html', parent[2]))
    svc = {"@context": "https://schema.org", "@type": "Service", "name": m["label"], "serviceType": parent[2].replace("&amp;", "&"),
           "description": m["desc"], "url": f"https://raabtadigital.com/{m['slug']}", "provider": ORG_REF, "areaServed": m["area"]}
    p += footer(ld_script([svc, faq_ld(m["faqs"]), crumbs_ld([("Home", ""), ("Services", "services"),
                (parent[2].replace("&amp;", "&"), m["svc"]), (m["label"], m["slug"])])]))
    pages[f'{m["slug"]}.html'] = p


def _add_links(page, title, slugs):
    sec = (f'<section class="band"><div class="wrap">{chead("Related", title)}'
           f'<div class="lcards">{"".join(any_card(x) for x in slugs)}</div></div></section>\n')
    pages[page] = pages[page].replace('<section class="band bur ctab">', sec + '<section class="band bur ctab">', 1)


_add_links("branding.html", "Branding <em>in Islamabad.</em>", ["branding-agency-islamabad"])
_add_links("web-development.html", "Websites <em>in Islamabad.</em>", ["website-development-islamabad"])
_add_links("seo-aeo-geo.html", "SEO by market <em>and industry.</em>", ["seo-services-pakistan", "seo-for-medical-billing-companies"])
_add_links("industry-healthcare.html", "SEO for <em>medical billing.</em>", ["seo-for-medical-billing-companies"])
_hub_mk = f'<section class="band alt"><div class="wrap">{chead("Pakistan &amp; specialist SEO", "Services <em>by market.</em>")}<div class="lcards">{"".join(mkt_card(m) for m in MARKETS)}</div></div></section>\n'
pages["guides.html"] = pages["guides.html"].replace('<section class="band bur ctab">', _hub_mk + '<section class="band bur ctab">', 1)

# extra structured data for pages that had none
EXTRA_LD = {
    "index.html": [{"@context": "https://schema.org", "@type": "WebSite", "name": "Raabta", "alternateName": "Raabta Digital",
                    "url": "https://raabtadigital.com/", "publisher": ORG_REF}],
    "about.html": [{"@context": "https://schema.org", "@type": "AboutPage", "url": "https://raabtadigital.com/about",
                    "mainEntity": dict(ORG_REF, founder=[
                        {"@type": "Person", "name": "Kashaf Noor", "jobTitle": "Co-founder", "sameAs": AUTHOR["sameAs"]},
                        {"@type": "Person", "name": "Minahil Noor", "jobTitle": "Co-founder"}])}],
    "contact.html": [{"@context": "https://schema.org", "@type": "ContactPage", "url": "https://raabtadigital.com/contact",
                      "mainEntity": dict(ORG_REF, email=EMAIL, contactPoint={"@type": "ContactPoint", "email": EMAIL,
                                         "contactType": "sales", "areaServed": ["US", "GB", "AE", "EU", "JP"], "availableLanguage": ["English", "Urdu"]})}],
    "services.html": [{"@context": "https://schema.org", "@type": "CollectionPage", "url": "https://raabtadigital.com/services",
                       "mainEntity": {"@type": "ItemList", "itemListElement": [
                           {"@type": "ListItem", "position": i + 1, "url": f"https://raabtadigital.com/{s[0]}", "name": s[2].replace("&amp;", "&")} for i, s in enumerate(SVC)]}}],
    "industries.html": [{"@context": "https://schema.org", "@type": "CollectionPage", "url": "https://raabtadigital.com/industries",
                         "mainEntity": {"@type": "ItemList", "itemListElement": [
                             {"@type": "ListItem", "position": i + 1, "url": f"https://raabtadigital.com/industry-{x[0]}", "name": x[1].replace("&amp;", "&")} for i, x in enumerate(IND)]}}],
}
for _k, _objs in EXTRA_LD.items():
    pages[_k] = pages[_k].replace("</body>", ld_script(_objs) + "</body>", 1)


DOMAIN = "https://raabtadigital.com"


def write_seo_files():
    import datetime
    today = datetime.date.today().isoformat()
    urls = []
    for name in sorted(pages):
        path = "" if name == "index.html" else name[:-5]
        pri = "1.0" if not path else ("0.9" if path in ("services", "industries", "contact", "about", "guides") else "0.8")
        urls.append(f"  <url><loc>{DOMAIN}/{path}</loc><lastmod>{today}</lastmod><priority>{pri}</priority></url>")
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    llms = ["# Raabta", "",
            "> Raabta (raabtadigital.com) is an AI-first digital agency headquartered in Islamabad, Pakistan, working with businesses in the USA, UK, UAE, Europe and Japan. It builds AI chatbots and AI agents, automates business and recruitment workflows, and runs SEO/AEO/GEO, digital marketing, branding, web/SaaS development and e-commerce projects. Founded by Kashaf Noor (business strategy, AI and technology) and Minahil Noor (brand and growth). Featured focus: recruitment and staffing automation. Pricing is by custom proposal after a free discovery call.",
            "", "## Services"]
    for sv in SVC:
        llms.append(f"- [{sv[2].replace('&amp;', '&')}]({DOMAIN}/{sv[0]}): {SVC_SEO[sv[0]]['desc']}")
    llms += ["", "## Industries"]
    for ind in IND:
        llms.append(f"- [{ind[1].replace('&amp;', '&')}]({DOMAIN}/industry-{ind[0]}): {IND_SEO[ind[0]]['desc']}")
    llms += ["", "## Recruitment automation by region"]
    for l in LOCATIONS:
        llms.append(f"- [{l['title'].split(' | ')[0]}]({DOMAIN}/{l['slug']}): {l['desc']}")
    llms += ["", "## Services by market"]
    for m in MARKETS:
        llms.append(f"- [{m['label']}]({DOMAIN}/{m['slug']}): {m['desc']}")
    llms += ["", "## Guides"]
    for g in GUIDES:
        llms.append(f"- [{g['h1']}]({DOMAIN}/{g['slug']}): {g['tldr']}")
    llms += ["", "## Company", f"- [About Raabta and founders]({DOMAIN}/about)", f"- [Contact / book a discovery call]({DOMAIN}/contact): {EMAIL}",
             f"- LinkedIn: {LINKEDIN}", f"- Instagram: {INSTAGRAM}", f"- Facebook: {FACEBOOK}", f"- X: {X_URL}", ""]
    open("llms.txt", "w").write("\n".join(llms))
    open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /landing.html\n\nSitemap: {DOMAIN}/sitemap.xml\n")


if __name__ == "__main__":
    import pathlib
    root = pathlib.Path(__file__).parent
    for name, html in pages.items():
        path = "" if name == "index.html" else name[:-5]
        if name[:-5] in HUB_SEO:
            import re as _re
            t, d = (e(x) for x in HUB_SEO[name[:-5]])
            html = _re.sub(r"<title>.*?</title>", f"<title>{t}</title>", html, count=1)
            html = _re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', html, count=1)
            html = _re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', html, count=1)
            html = _re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', html, count=1)
        html = html.replace("</head>", f'<link rel="canonical" href="{DOMAIN}/{path}">\n<meta property="og:url" content="{DOMAIN}/{path}">\n</head>', 1)
        (root / name).write_text(html, encoding="utf-8")
        print("wrote", name)
    write_seo_files()
    print("wrote sitemap.xml, robots.txt")
