"""Location pages and guides for Raabta (SEO / AEO / GEO).

Every claim here is general and checkable. No client results, prices or testimonials.
Each guide opens with a short direct answer (for answer engines) and ends with FAQs.
"""

AUTHOR = {"name": "Kashaf Noor", "role": "Co-founder, Raabta Digital",
          "url": "https://raabtadigital.com/about", "sameAs": ["https://www.linkedin.com/in/kashaf-noor-/"]}
PUBLISHED = "2026-12-11"

# ------------------------------------------------------------------ LOCATIONS
LOCATIONS = [
    dict(
        slug="recruitment-automation-uk", country="United Kingdom", short="UK", img="london",
        alt="London skyline at night",
        title="Recruitment Automation for UK Agencies | Raabta",
        desc="AI recruitment automation for UK recruitment and staffing agencies: CV screening, CRM updates, interview scheduling and candidate updates, built around UK GDPR.",
        headline="Recruitment automation for <em>UK agencies.</em>",
        intro=["UK recruitment and staffing agencies run on speed: the first good shortlist usually wins the client. We automate the admin between an application arriving and an interview being booked, so your consultants spend their day on calls.",
               "Workflows are built around UK GDPR and your existing CRM, and every important decision stays with a recruiter."],
        context=[("Temp and contract volume", "High-volume desks in construction, driving, industrial and healthcare need candidates contacted, checked and booked fast. Automation handles the chasing; consultants handle the people."),
                 ("Compliance paperwork", "Right-to-work evidence, certificates and references have to be collected and stored properly. We automate the requests, reminders and filing, while your team still carries out and signs off the checks."),
                 ("Busy CRMs", "Most UK agencies already use a recruitment CRM such as Bullhorn, Vincere, JobAdder or Firefish. We connect to what you have instead of asking you to switch.")],
        compliance="Candidate data in the UK is covered by UK GDPR and the Data Protection Act 2018. We keep data inside your own systems where possible, document what each automation does, and keep a person reviewing any decision about a candidate. Your own compliance and legal advisers remain responsible for your policies.",
        hours="Our working day overlaps the full UK business day, so calls and support happen in UK hours.",
        faqs=[("Do you work with UK recruitment agencies?",
               "Yes. We build recruitment automation for UK recruitment and staffing agencies, from small specialist desks to multi-branch temp agencies. Work is done remotely, with calls and support during UK business hours."),
              ("Can you connect to Bullhorn, Vincere or JobAdder?",
               "In most cases, yes. We connect to recruitment CRMs through their APIs or automation platforms such as Make, Zapier or n8n. We confirm what your CRM and plan allow during the discovery call, before any work starts."),
              ("Is AI CV screening allowed under UK GDPR?",
               "AI can help organise and summarise applications, but UK GDPR limits decisions made solely by automated means that significantly affect people. That is why our workflows keep a recruiter making the decision. Check your own policy with your data protection adviser."),
              ("How long does a recruitment automation project take?",
               "A first workflow, such as CV intake plus CRM updates, usually takes a few weeks. Larger projects are planned in stages so you see value early. You get a clear scope and timeline in the proposal after the discovery call.")]),
    dict(
        slug="recruitment-automation-uae", country="United Arab Emirates", short="UAE", img="dubai",
        alt="Dubai skyline at night",
        title="Recruitment Automation for UAE & Dubai Agencies | Raabta",
        desc="AI recruitment automation for recruitment agencies in Dubai and the UAE: high-volume CV intake, screening support, WhatsApp-friendly candidate updates and CRM workflows.",
        headline="Recruitment automation for <em>Dubai and the UAE.</em>",
        intro=["Recruitment agencies in Dubai and across the UAE often receive hundreds of applications for a single role, from candidates in many countries. We automate intake, sorting and candidate updates so your team can focus on the shortlist.",
               "We are one hour ahead of the UAE, so we work in your business day."],
        context=[("Very high application volume", "Popular roles attract applicants from across the region and beyond. Automation reads, tags and organises every application so nothing good is buried in an inbox."),
                 ("Candidates expect quick replies", "Many candidates in the region prefer messaging over email. We can set up status updates and interview reminders through the channels your agency already uses, including WhatsApp Business."),
                 ("Documents and onboarding", "Placements involve passports, certificates and onboarding documents. We automate the requests, reminders and tracking, while your team checks every document.")],
        compliance="The UAE has a federal personal data protection law (Federal Decree-Law No. 45 of 2021), and free zones such as DIFC and ADGM have their own data protection rules. We design workflows to support your obligations and keep a recruiter reviewing decisions about candidates. Your legal advisers remain responsible for your compliance.",
        hours="Pakistan is one hour ahead of the UAE, so our full working day overlaps yours.",
        faqs=[("Do you work with recruitment agencies in Dubai?",
               "Yes. We work remotely with recruitment and staffing agencies in Dubai, Abu Dhabi and across the UAE. Our working hours overlap the UAE business day, so calls and support happen in your time zone."),
              ("Can candidates get updates on WhatsApp?",
               "Yes, where your agency uses WhatsApp Business. We can send application confirmations, interview reminders and status updates through approved WhatsApp message flows, alongside email."),
              ("How do you handle large numbers of applications?",
               "Applications from job boards, email and forms are collected in one place, parsed and tagged against the role requirements. Recruiters then review a ranked, summarised list instead of reading every CV from scratch."),
              ("Does AI replace our recruiters?",
               "No. AI prepares the work: reading CVs, summarising, scheduling and sending updates. Recruiters still decide who to shortlist, speak to clients and build relationships, which is where agencies win placements.")]),
    dict(
        slug="recruitment-automation-usa", country="United States", short="USA", img="nyc",
        alt="New York skyline at night",
        title="Recruitment Automation for US Staffing Agencies | Raabta",
        desc="AI recruitment automation for US staffing and recruiting firms: candidate intake, screening support, ATS updates and interview scheduling, with humans making hiring decisions.",
        headline="Recruitment automation for <em>US staffing firms.</em>",
        intro=["US staffing and recruiting firms compete on speed to submit. We automate candidate intake, ATS updates, scheduling and follow-ups, so recruiters spend more time on the phone with candidates and clients.",
               "Every workflow keeps a recruiter in the loop for decisions about people."],
        context=[("Speed to submit", "The first strong candidate submitted often gets the interview. Automation parses and organises applicants as they arrive, so recruiters can submit sooner."),
                 ("Scheduling across time zones", "Interviews across Eastern, Central, Mountain and Pacific time eat recruiter hours. Automated scheduling offers open slots and sends reminders without back-and-forth email."),
                 ("ATS hygiene", "Whether you run Bullhorn, JobAdder or another ATS, records go stale fast. We automate updates, notes and status changes so your data stays usable.")],
        compliance="Rules on automated hiring tools are growing in the US. For example, New York City's Local Law 144 requires bias audits and notices for automated employment decision tools. We design workflows where AI supports recruiters rather than making hiring decisions on its own. Your legal counsel remains responsible for your compliance.",
        hours="We hold calls in US mornings (our evenings), so meetings fit your business day.",
        faqs=[("Do you work with US staffing agencies?",
               "Yes. We build recruitment automation for US staffing and recruiting firms remotely. Calls are scheduled in US business hours, and you get a written scope and timeline before any work starts."),
              ("Which ATS platforms can you connect to?",
               "We regularly work through ATS and CRM APIs and automation platforms such as Make, Zapier and n8n. Bullhorn, JobAdder and similar systems can usually be connected. We confirm what your system allows during discovery."),
              ("Is it legal to use AI to screen candidates in the US?",
               "AI tools can be used in hiring, but some places regulate them, such as New York City's Local Law 144. We build tools that help recruiters review candidates rather than automatically rejecting them. Ask your counsel about your own obligations."),
              ("What should we automate first?",
               "Start where recruiters lose the most hours each week, usually CV intake and ATS data entry, or interview scheduling. One focused workflow shows results quickly and tells you what to automate next.")]),
]

# ------------------------------------------------------------------ GUIDES
GUIDES = [
    dict(
        slug="ai-cv-screening-guide", img="recruit", alt="A recruiter reviewing a candidate",
        title="How Recruitment Agencies Can Use AI to Screen CVs | Raabta",
        desc="A practical guide to AI CV screening for recruitment agencies: what AI does well, where recruiters must stay in control, and how to set it up step by step.",
        h1="How recruitment agencies can use AI to screen CVs, without losing control",
        tldr="AI CV screening reads each application, pulls out skills, experience and location, compares them with the job requirements and gives recruiters a summarised, ranked list. It saves the hours spent reading every CV. Recruiters should still make the shortlist decision, check edge cases and review the AI's criteria for bias.",
        sections=[
            ("What AI CV screening actually does", [
                "Most AI screening tools do three jobs. First, they parse the CV: turning a PDF or Word file into structured data such as job titles, dates, skills, qualifications and location. Second, they compare that data with the requirements of the role. Third, they summarise each candidate in a few lines and suggest an order for review.",
                "The useful output is not a yes or no. It is a short, consistent summary for every applicant, so a recruiter can review fifty candidates in the time it used to take to read ten."]),
            ("Where AI helps most", [], [
                "High-volume roles where most applications do not match the basics (location, right to work, required licence or certificate).",
                "Finding good candidates already sitting in your CRM from past campaigns.",
                "Writing a consistent candidate summary for client submissions.",
                "Flagging missing information so the candidate can be asked for it straight away."]),
            ("Where recruiters must stay in control", [
                "AI can be confidently wrong. It can misread a career change, undervalue experience described in unusual words, or copy bias from past hiring data. In the UK and EU, data protection law also limits decisions made solely by automated means that significantly affect people, and some US jurisdictions, such as New York City, regulate automated hiring tools.",
                "The safe pattern is simple: AI prepares, a recruiter decides. Nobody should be rejected only because a model gave them a low score."]),
            ("How to set it up, step by step", [], [
                "Write clear requirements for each role: must-haves, nice-to-haves and deal-breakers.",
                "Collect applications in one place: job boards, email and your website form.",
                "Parse every CV into your CRM or ATS automatically.",
                "Score and summarise against the written requirements, not against past hires.",
                "Have a recruiter review the list, including a sample of low-scored candidates.",
                "Send every applicant a status update, whatever the outcome.",
                "Review the results monthly and adjust the criteria."]),
            ("What it costs and how long it takes", [
                "Cost depends on your volume, your CRM and how much is custom-built. A focused first workflow, such as intake and parsing into your CRM, is usually a project of a few weeks. Start with one role type or one desk, measure the time saved, then expand."]),
        ],
        faqs=[("Is AI CV screening accurate?",
               "It is good at reading and organising information, and weaker at judging unusual careers or skills described in unexpected words. Accuracy improves with clear written requirements and regular recruiter review of what the AI suggests."),
              ("Can AI CV screening be biased?",
               "Yes. If a model learns from past hiring decisions, it can repeat past bias. Screen against written job requirements, avoid using protected characteristics, review low-scored candidates by hand and check the results regularly."),
              ("Do we need a new ATS to use AI screening?",
               "Usually not. Most screening workflows can connect to your current CRM or ATS through its API or an automation platform, so your team keeps working in the system it knows.")],
        related=["recruitment-automation", "recruitment-automation-guide", "industry-recruitment"]),
    dict(
        slug="recruitment-automation-guide", img="hiring", alt="Two people in a job interview",
        title="What Can a Recruitment Agency Automate? A Checklist | Raabta",
        desc="A practical checklist of recruitment agency tasks you can automate with AI and workflow tools, from candidate intake and CRM updates to scheduling and client reporting.",
        h1="What can a recruitment agency automate? A practical checklist",
        tldr="A recruitment agency can automate most repeatable admin: collecting applications, parsing CVs into the CRM, screening support, interview scheduling, candidate status updates, reference and document requests, timesheet reminders and client reporting. Relationship work, such as client calls, candidate conversations and final hiring decisions, should stay with recruiters.",
        sections=[
            ("Candidate side", [], [
                "Application intake from job boards, email and web forms into one place.",
                "CV parsing and duplicate checks in your CRM or ATS.",
                "Screening support: summaries and a suggested order for review.",
                "Automatic acknowledgements and status updates for every applicant.",
                "Interview scheduling with reminders by email or messaging.",
                "Requests and reminders for documents, certificates and references.",
                "Re-engaging past candidates when a matching role opens."]),
            ("Client side", [], [
                "Logging new job orders from email into the CRM.",
                "Formatting candidate profiles for client submissions.",
                "Weekly status reports for each open role.",
                "Follow-up reminders after interviews and offers."]),
            ("Back office", [], [
                "Timesheet reminders and collection for temp workers.",
                "Onboarding checklists that update as documents arrive.",
                "Recruiter dashboards: activity, pipeline and time-to-shortlist."]),
            ("What not to automate", [
                "Do not automate the final decision about a candidate, sensitive conversations, or anything a client is paying for your judgement on. Automation should give recruiters more time for these, not replace them."]),
            ("Where to start", [
                "Ask each recruiter where they lose the most hours in a normal week. The answer is usually CRM data entry, chasing documents or scheduling. Automate that one workflow first, measure the hours saved, then move to the next."]),
        ],
        faqs=[("What is recruitment automation?",
               "Recruitment automation uses software, including AI, to handle repeatable hiring tasks such as collecting applications, updating the CRM, scheduling interviews and sending candidate updates, so recruiters can focus on people."),
              ("Which tools are used for recruitment automation?",
               "Common building blocks are your recruitment CRM or ATS, an automation platform such as Make, Zapier or n8n, an AI model for reading and summarising CVs, and email or messaging channels for candidate updates."),
              ("Is recruitment automation only for large agencies?",
               "No. Small agencies often benefit most, because each consultant handles both sales and delivery. Automating admin gives a small team back hours every week without hiring.")],
        related=["recruitment-automation", "ai-cv-screening-guide", "recruitment-automation-uk"]),
    dict(
        slug="what-is-aeo-geo", img="seo", alt="Analytics graphs on a laptop screen",
        title="What Are AEO and GEO? Showing Up in AI Search | Raabta",
        desc="AEO (answer engine optimisation) and GEO (generative engine optimisation) explained: how they differ from SEO and how to get your business cited in AI answers.",
        h1="What are AEO and GEO? How to show up in AI search answers",
        tldr="AEO (answer engine optimisation) makes your content easy for search features and assistants to quote as a direct answer. GEO (generative engine optimisation) helps AI tools such as ChatGPT, Gemini, Perplexity and Google's AI Overviews understand, trust and cite your business. Both build on good SEO: clear pages, real expertise and structured information.",
        sections=[
            ("SEO, AEO and GEO in one line each", [], [
                "SEO: rank web pages in search results so people click through.",
                "AEO: be the short, direct answer that a search feature or voice assistant reads out.",
                "GEO: be the source an AI assistant uses and cites when it writes its own answer."]),
            ("Why it matters now", [
                "More people ask questions in AI assistants and read AI summaries at the top of search results. If your business is not described clearly and consistently on the web, these tools may ignore you or describe you wrongly."]),
            ("How to optimise for AEO", [], [
                "Answer one clear question per section, in the first 40 to 60 words.",
                "Use question-style headings that match how people ask.",
                "Add FAQ sections with short, factual answers.",
                "Use structured data (schema.org) for your organisation, services, FAQs and articles."]),
            ("How to optimise for GEO", [], [
                "Describe exactly what you do, for whom and where, the same way on every page and profile.",
                "Publish original, specific content: real processes, real numbers you can stand behind, named authors.",
                "Make your site easy to read for machines: fast pages, clean HTML, a sitemap and an llms.txt summary.",
                "Earn mentions on other trusted sites, such as directories, partners and industry media."]),
            ("How to measure it", [
                "Track search traffic and queries in Google Search Console, watch for AI referrals in your analytics, and regularly ask the main AI assistants about your category to see whether and how you are mentioned."]),
        ],
        faqs=[("Is GEO replacing SEO?",
               "No. GEO builds on SEO. AI assistants still rely heavily on content that is easy to find, crawl and trust, which is what good SEO produces. Think of AEO and GEO as extra layers on top of a solid SEO foundation."),
              ("What is llms.txt?",
               "llms.txt is a plain-text file at the root of a website that summarises what the site is about and links to its key pages, written for AI tools. It is a proposed convention, so treat it as a helpful extra, not a ranking guarantee."),
              ("How long does AEO and GEO take to work?",
               "Technical fixes and structured data can be done in days, but being picked up and cited by search features and AI tools usually takes weeks to months, depending on your site's authority and how often it is crawled.")],
        related=["seo-aeo-geo", "ai-agent-vs-chatbot", "digital-marketing"]),
    dict(
        slug="ai-agent-vs-chatbot", img="ai", alt="A robot assistant",
        title="AI Agent vs Chatbot: What's the Difference? | Raabta",
        desc="AI agent vs chatbot explained in plain English: what each one does, real business examples, and how to decide which one your business needs.",
        h1="AI agent vs chatbot: what's the difference, and which do you need?",
        tldr="A chatbot answers questions in a conversation, using a script or your knowledge base. An AI agent can also take actions in your systems, such as updating a CRM, booking a meeting or sending a follow-up, by deciding which steps to take. Choose a chatbot to answer questions; choose an agent when the work needs doing, not just explaining.",
        sections=[
            ("What a chatbot does", [
                "A chatbot talks. It answers questions on your website, WhatsApp or internal tools, using rules or an AI model trained on your content. A good one answers instantly, at any hour, and hands over to a person when it is unsure."]),
            ("What an AI agent does", [
                "An AI agent acts. It is given a goal and access to tools, then decides which steps to take: look up a record, update a CRM, draft an email, book a call. Agents are powerful but need clear limits, logs and human approval for important actions."]),
            ("Examples side by side", [], [
                "Customer questions about prices or opening hours: chatbot.",
                "Qualifying a lead and booking a call in the calendar: agent.",
                "Answering staff questions about HR policy: chatbot.",
                "Reading new CVs, updating the ATS and messaging candidates: agent.",
                "Order status questions: chatbot connected to your order system."]),
            ("How to choose", [
                "If success means a question is answered, start with a chatbot. If success means a task is completed in your systems, you need an agent. Many businesses start with a chatbot, then give it a few safe actions once it is trusted."]),
        ],
        faqs=[("Is ChatGPT a chatbot or an agent?",
               "ChatGPT is mainly a conversational assistant, so it behaves like a chatbot. When it is connected to tools that let it take actions, such as browsing or running tasks, it starts working more like an agent."),
              ("Are AI agents safe to use in a business?",
               "They can be, with the right limits: access only to the systems they need, human approval for important actions, and a log of everything they do. Start with low-risk tasks and expand as trust grows."),
              ("Which is cheaper, a chatbot or an AI agent?",
               "A chatbot is usually quicker and cheaper to build, because it mostly answers questions. Agents need integrations, permissions and testing, so they take more work, but they can save more time.")],
        related=["ai-agents-chatbots", "business-automation", "what-is-aeo-geo"]),
]
