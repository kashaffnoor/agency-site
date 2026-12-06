"""SEO / AEO / GEO data for Raabta service and industry pages.

Titles and descriptions target each page's P1 keywords from the keyword sheet.
FAQs answer real search questions in 40-70 words, so answer engines can quote them.
"""

SVC_SEO = {
    "ai-agents-chatbots": dict(
        title="AI Chatbot & AI Agent Development Company | Raabta",
        desc="Custom AI chatbots and AI agents for websites, WhatsApp and internal teams, trained on your data. Serving businesses in the USA, UK, UAE, Europe and Japan.",
        service="AI chatbot and AI agent development",
        faqs=[
            ("What is the difference between an AI agent and a chatbot?",
             "A chatbot answers questions in a conversation. An AI agent can also take actions, such as booking a meeting, updating a CRM or sending a follow-up email. Raabta builds both, and many projects combine them: a chatbot that talks to customers and an agent that completes the task behind it."),
            ("Can an AI chatbot be trained on our own documents and website?",
             "Yes. We use retrieval-augmented generation (RAG), which lets the chatbot answer from your website, PDFs, FAQs and policies instead of guessing. Answers stay grounded in your content, and the bot can say when it does not know and hand the conversation to a person."),
            ("Do you build WhatsApp and multilingual chatbots?",
             "Yes. We build assistants for website chat, WhatsApp Business, email and internal tools such as Slack or Microsoft Teams. They can work in English, Arabic, Japanese and other languages, which suits businesses serving customers across the UAE, Europe and Japan."),
            ("How much does a custom AI chatbot cost?",
             "Cost depends on the channels, the integrations and the volume of content the bot must learn. Raabta does not sell fixed packages: after a free discovery call we send a custom proposal with a clear scope, timeline and price for your use case."),
            ("Is our data safe with an AI chatbot?",
             "We design each assistant to use only the data it needs, keep sensitive information out of prompts where possible, and add guardrails and human hand-off. We also follow the privacy requirements of your industry and region, such as GDPR in Europe and the UK."),
        ]),
    "business-automation": dict(
        title="AI Automation Agency | Workflow & Business Process Automation",
        desc="Raabta automates repetitive work with AI, n8n, Make, Zapier and custom code: CRM updates, invoices, reports and follow-ups. For teams in the USA, UK, UAE and Europe.",
        service="Business process and workflow automation",
        faqs=[
            ("What does an AI automation agency do?",
             "An AI automation agency finds the repetitive tasks in your business, such as data entry, follow-ups, reports and document handling, and builds workflows that do them automatically. Raabta maps your process, connects your tools, adds AI where it helps, and documents everything so your team stays in control."),
            ("Which tools do you use: n8n, Make or Zapier?",
             "We choose the tool that fits your workflow, budget and data rules. Zapier is quick for simple links, Make handles more complex logic, and n8n can be self-hosted for more control. For heavier needs we use Google Apps Script or custom code and APIs."),
            ("What business processes can be automated?",
             "Common examples are CRM updates, lead capture and routing, invoice and document processing, client onboarding, scheduled reports, email follow-ups and syncing data between apps. If a task follows clear rules and happens often, it is usually a good candidate."),
            ("How long does a workflow automation project take?",
             "A single workflow can often go live within one to two weeks. Larger projects that connect several systems take longer and are delivered in stages, so you see results early. We confirm the timeline in your proposal after the discovery call."),
            ("Will automation replace our team?",
             "No. Automation removes repetitive admin so your team can spend time on customers and decisions. We keep people in the loop for approvals and exceptions, and we train your team to monitor and adjust the workflows."),
        ]),
    "recruitment-automation": dict(
        title="Recruitment Automation for Staffing Agencies | Raabta",
        desc="Automate candidate intake, CV parsing, screening, ATS/CRM updates and interview scheduling, with recruiters in control. For staffing agencies in the USA, UK, UAE and Europe.",
        service="Recruitment process automation",
        faqs=[
            ("What is recruitment automation?",
             "Recruitment automation uses software and AI to handle repetitive hiring tasks: collecting applications, parsing CVs, updating the ATS or recruitment CRM, scheduling interviews and sending candidate updates. Recruiters keep the decisions; the system handles the admin around them."),
            ("How does CV parsing work?",
             "CV parsing reads a resume and extracts structured data such as name, contact details, skills, experience and education. Raabta connects parsing to your ATS or CRM, so a new application becomes a complete candidate record without anyone typing it in."),
            ("Can you automate Bullhorn and other recruitment CRMs?",
             "Yes. We connect to the tools staffing agencies already use, including Bullhorn, JobAdder, Vincere, Recruit CRM, Zoho Recruit and others with an API, as well as job boards, email and calendars. The exact setup depends on the access each platform provides."),
            ("Is AI resume screening fair and compliant?",
             "AI should support recruiters, not make final hiring decisions. We design screening to summarise candidates against job requirements, keep a human reviewer at every important step, and avoid using protected characteristics. We also align workflows with rules such as GDPR and local hiring guidance."),
            ("How much time can recruitment automation save?",
             "It depends on your volume and current process. The biggest gains usually come from removing manual CV entry, back-and-forth interview scheduling and repetitive candidate emails. During discovery we map your workflow and show where the hours are going before we build anything."),
        ]),
    "seo-aeo-geo": dict(
        title="SEO, AEO & GEO Agency | Rank on Google and AI Search",
        desc="Technical SEO, answer engine optimization (AEO) and generative engine optimization (GEO) so your business shows up on Google, ChatGPT, Gemini and Perplexity.",
        service="SEO, answer engine optimization and generative engine optimization",
        faqs=[
            ("What is AEO (answer engine optimization)?",
             "AEO is the practice of structuring content so answer engines and AI assistants can pick it up as a direct answer. It focuses on clear question-and-answer content, FAQ and schema markup, and concise, factual explanations that tools like Google AI Overviews and ChatGPT can quote."),
            ("What is GEO (generative engine optimization)?",
             "GEO helps your brand get mentioned and cited in AI-generated answers from tools such as ChatGPT, Gemini and Perplexity. It combines authoritative content, consistent brand information across the web, structured data and pages that clearly explain who you are and what you offer."),
            ("What is the difference between SEO, AEO and GEO?",
             "SEO helps you rank in traditional search results. AEO helps your content become the direct answer to a question. GEO helps AI models understand and recommend your business. Raabta works on all three together, because they share the same foundation: a fast, well-structured site with genuinely useful content."),
            ("How long does SEO take to show results?",
             "Technical fixes can improve things within weeks, but meaningful organic growth usually takes three to six months, depending on competition and your starting point. We set up Google Search Console and analytics first, so progress is measured from a clear baseline."),
            ("Do you offer SEO for B2B and medical billing companies?",
             "Yes. Our current SEO work includes US medical billing and credentialing companies and B2B technology businesses. We focus on keywords that bring qualified inquiries, not just traffic, and on location and service pages for the markets you sell to."),
        ]),
    "digital-marketing": dict(
        title="B2B Lead Generation & Social Media Marketing Agency | Raabta",
        desc="Social media management, content, Google and Meta ads, LinkedIn and cold email lead generation, tracked against clear goals. For businesses in the USA, UK, UAE and Europe.",
        service="Digital marketing, social media and lead generation",
        faqs=[
            ("What does a digital marketing agency do for B2B companies?",
             "For B2B companies we combine LinkedIn content, targeted ads, email and outbound outreach, and landing pages built to convert. The goal is a steady flow of qualified conversations, measured monthly against agreed targets rather than likes and impressions."),
            ("Should we use Google Ads or Meta ads?",
             "Google Ads captures people already searching for what you offer, so it suits high-intent services. Meta ads build awareness and reach people before they search. Many businesses use both; we recommend a split based on your audience, offer and budget."),
            ("Do you manage social media accounts?",
             "Yes. We plan, create and publish content for LinkedIn, Instagram, Facebook and X, keep a consistent brand voice, and report on what is working. Our co-founder Minahil Noor leads brand and social strategy."),
            ("How do you measure marketing results?",
             "We agree goals at the start, such as qualified leads, booked calls or cost per lead, then set up tracking and share a monthly report with what we did, what it achieved and what we will change next."),
        ]),
    "branding": dict(
        title="Branding Agency | Brand Identity, Logo & Strategy | Raabta",
        desc="Brand strategy, logo and visual identity, brand guidelines, pitch decks and social templates for startups and growing businesses worldwide.",
        service="Branding and brand identity design",
        faqs=[
            ("What is included in a brand identity?",
             "A brand identity usually includes a logo, colour palette, typography, imagery style and brand guidelines that explain how to use them. Raabta also creates ready-to-use assets such as social media templates, pitch decks and company profiles so the identity is used consistently."),
            ("How long does a branding project take?",
             "A focused brand identity project typically takes a few weeks, from strategy and concepts to final files and guidelines. Larger rebrands with naming or many assets take longer. We share a clear timeline in the proposal."),
            ("Do you work with startups?",
             "Yes. We help startups define their positioning, create an identity that looks credible to customers and investors, and build pitch decks and launch assets."),
        ]),
    "web-development": dict(
        title="Web Development & SaaS Development Company | Raabta",
        desc="Fast, SEO-ready business websites, custom web apps, dashboards and SaaS MVPs with AI built in. Design, development, deployment and maintenance for clients worldwide.",
        service="Web, web application and SaaS development",
        faqs=[
            ("How much does it cost to build a website or SaaS MVP?",
             "It depends on the number of pages or features, integrations and design needs. A business website is a smaller project than a SaaS MVP with user accounts, payments and dashboards. Raabta does not use fixed packages; you receive a custom proposal after a free discovery call."),
            ("Which technologies do you use?",
             "We choose the stack for your goals: modern static and Next.js sites for speed and SEO, WordPress or Webflow when your team needs to edit easily, and React with Python or Node.js back ends for web apps and SaaS products, plus AI APIs where they add value."),
            ("Can you add AI features to an existing product?",
             "Yes. We add features such as AI search, chat assistants, document processing and automated summaries to existing web apps and SaaS products, connected to your current data and tools."),
            ("Do you offer website maintenance?",
             "Yes. We offer ongoing site management, including updates, monitoring, performance and SEO improvements, so your website keeps working well after launch."),
        ]),
    "ecommerce": dict(
        title="Shopify & E-commerce Development Agency | Raabta",
        desc="Shopify and WooCommerce store development, conversion optimisation, e-commerce SEO and automation for orders, inventory and customer support.",
        service="E-commerce development and growth",
        faqs=[
            ("Shopify or WooCommerce: which is better?",
             "Shopify is easier to run and scales well with less maintenance, so it suits most growing brands. WooCommerce gives more control and suits businesses already on WordPress. We recommend the platform based on your products, team and growth plans."),
            ("What can be automated in an online store?",
             "Order updates, inventory sync across channels, abandoned cart and post-purchase emails, product content workflows and first-line customer support with an AI assistant are common examples. Automation reduces manual work as order volume grows."),
            ("Do you help with e-commerce marketing and SEO?",
             "Yes. We combine store SEO, product page optimisation, ads and email retention campaigns so the store brings in traffic and turns visitors into repeat customers."),
        ]),
}

IND_SEO = {
    "recruitment": dict(
        title="AI & Automation for Recruitment and Staffing Agencies | Raabta",
        desc="Recruitment automation, CV parsing, AI screening support, ATS integrations and websites for recruitment and staffing agencies in the USA, UK, UAE and Europe.",
        faqs=[
            ("How do staffing agencies use AI?",
             "Staffing agencies use AI to parse CVs, summarise candidates against job requirements, match candidates to open roles, schedule interviews and keep candidates updated. Raabta builds these workflows around your existing ATS, with recruiters reviewing every important decision."),
            ("Can recruitment automation work with our existing ATS?",
             "In most cases, yes. We connect to platforms such as Bullhorn, JobAdder, Vincere, Recruit CRM and Zoho Recruit through their APIs, so you keep the tools your team already knows."),
            ("Why is recruitment Raabta's featured focus?",
             "Recruitment teams handle a high volume of repetitive admin, which makes the impact of automation easy to see. We have made it our first focus so we can build deep, practical expertise for agencies."),
        ]),
    "healthcare": dict(
        title="Automation, SEO & Websites for Healthcare and Medical Billing",
        desc="Administrative automation, patient communication workflows, websites and SEO for clinics, medical practices and US medical billing companies.",
        faqs=[
            ("Can clinics and medical practices automate administrative work?",
             "Yes. Appointment reminders, inquiry handling, document processing and reporting are common workflows to automate. Any solution that touches patient information is designed around the privacy rules that apply, such as HIPAA in the US."),
            ("Do you offer SEO for medical billing companies?",
             "Yes. We currently work on SEO for US medical billing, revenue cycle management and credentialing companies, focusing on service and location keywords that bring qualified provider inquiries."),
            ("Can an AI chatbot be used on a healthcare website?",
             "An AI assistant can answer general questions about services, hours and booking, and route visitors to the right team. It should not give medical advice, so we design it with clear limits and hand-off to staff."),
        ]),
    "professional-services": dict(
        title="AI Automation for Law, Accounting & Consulting Firms | Raabta",
        desc="Client onboarding automation, AI knowledge assistants, document workflows and CRM automation for law firms, accounting firms, consultancies and B2B service companies.",
        faqs=[
            ("How can AI help a law or accounting firm?",
             "AI can draft first versions of routine documents, answer internal questions from your knowledge base, organise client documents and automate onboarding emails. Professionals stay responsible for the advice; AI removes the repetitive work around it."),
            ("What is an AI knowledge assistant?",
             "It is a private assistant trained on your firm's documents, templates and policies, so your team can find answers quickly instead of searching through folders and inboxes."),
            ("Can you automate client onboarding?",
             "Yes. We automate intake forms, document collection, engagement letters, CRM records and welcome emails, so every new client follows the same smooth process."),
        ]),
    "ecommerce-retail": dict(
        title="E-commerce & Retail Automation, Shopify and Marketing | Raabta",
        desc="Shopify development, AI customer support, product content workflows, inventory automation and e-commerce marketing for retail brands.",
        faqs=[
            ("How can AI help an online store?",
             "AI can answer common customer questions around the clock, write first drafts of product descriptions, recommend products and summarise reviews. Combined with automation, it also keeps orders and inventory in sync."),
            ("Do you build Shopify stores?",
             "Yes. We design and develop Shopify stores, migrate stores from other platforms and improve existing stores for speed and conversion."),
            ("Can you help retail brands sell online?",
             "Yes. We help brands move from offline to online with a store, product content, payment and shipping integrations, and the marketing to bring in their first customers."),
        ]),
    "real-estate": dict(
        title="Lead Automation, CRM & Websites for Real Estate | Raabta",
        desc="Automated lead capture, qualification and follow-up, CRM integrations, property listing workflows and websites for real estate agents and developers.",
        faqs=[
            ("How can real estate agents automate lead follow-up?",
             "Leads from portals, ads and your website can be captured into one CRM automatically, qualified with a few questions, and followed up by email or WhatsApp within minutes, so no inquiry goes cold."),
            ("Can a chatbot qualify property buyers?",
             "Yes. An AI assistant can ask about budget, location, timing and property type, then book a viewing or pass the lead to an agent with a summary."),
            ("Do you build real estate websites?",
             "Yes. We build fast, SEO-ready websites with property listings, inquiry forms and CRM integration."),
        ]),
    "saas-technology": dict(
        title="SaaS Development, AI Integration & Growth for Tech Companies",
        desc="MVP and SaaS development, AI feature integration, product websites, technical consulting and digital acquisition for SaaS and technology companies.",
        faqs=[
            ("Can you build a SaaS MVP?",
             "Yes. We design and build MVPs with the core features needed to test your idea with real users, then help you improve and scale the product based on feedback."),
            ("How do you add AI features to a SaaS product?",
             "We identify where AI creates real value for your users, such as search, assistants, summaries or automation, then integrate the right models and APIs with your existing data and architecture."),
            ("Do you help SaaS companies with SEO and acquisition?",
             "Yes. We build product websites that convert and run SEO, AEO and paid campaigns aimed at qualified sign-ups and demo requests."),
        ]),
}

HUB_SEO = {
    "index": ("AI Automation Agency for Recruitment, Marketing & Growth | Raabta",
              "Raabta is an AI-first digital agency: AI chatbots and agents, workflow and recruitment automation, SEO/AEO/GEO, marketing and web development for the USA, UK, UAE, Europe and Japan."),
    "services": ("AI Automation, Chatbot, SEO & Web Development Services | Raabta",
                 "Explore Raabta's services: AI agents and chatbots, business and recruitment automation, SEO, AEO and GEO, digital marketing, branding, web and SaaS development, and e-commerce."),
    "industries": ("AI Automation & Digital Growth by Industry | Raabta",
                   "AI automation and digital growth for recruitment and staffing, healthcare and medical billing, professional services, e-commerce, real estate and SaaS companies."),
    "about": ("About Raabta – AI-First Digital Agency & Founders",
              "Raabta is an AI-first digital agency founded by Kashaf Noor and Minahil Noor, connecting strategy, technology and growth for businesses worldwide."),
    "contact": ("Contact Raabta – Book a Free Discovery Call",
                "Talk to Raabta about AI automation, chatbots, recruitment automation, SEO, marketing or web development. We reply within one business day."),
}
