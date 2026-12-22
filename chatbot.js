/* Raabta assistant: an automated FAQ helper that answers common questions and passes leads to contact.php.
   It is clearly labelled as automated; real replies come from the team by email. */
(function () {
  if (window.__raabtaChat) return; window.__raabtaChat = true;
  var EMAIL = 'info@raabtadigital.com', loadedAt = Date.now();
  var track = function (n, p) { try { if (window.gtag) gtag('event', n, p || {}); } catch (e) {} };

  // ---------- knowledge base (keep answers true to the website) ----------
  var KB = [
    { k: ['seo', 'google', 'rank', 'aeo', 'geo', 'chatgpt', 'search', 'traffic', 'maps', 'business profile'],
      a: 'We do SEO, local SEO, Google Business Profile setup and AI search optimisation (AEO/GEO), so your business shows up on Google, Google Maps and in answers from ChatGPT and Gemini. Every month you get a plain report from Search Console and Analytics.',
      l: [['SEO, AEO & GEO', 'seo-aeo-geo.html'], ['SEO in Pakistan', 'seo-services-pakistan.html']] },
    { k: ['brand', 'logo', 'identity', 'design', 'guideline', 'colour', 'color', 'font'],
      a: 'We build complete brand identities: strategy, logo, colours, typography, brand guidelines and ready-to-use social media and presentation templates, so you look the same everywhere.',
      l: [['Branding & Creative', 'branding.html'], ['Branding in Islamabad', 'branding-agency-islamabad.html']] },
    { k: ['website', 'web', 'site', 'landing', 'app', 'saas', 'develop', 'redesign', 'shopify', 'ecommerce', 'e-commerce', 'store'],
      a: 'We design and build fast, mobile-first websites, landing pages, web apps and SaaS products, with SEO and analytics set up from day one. We also do redesigns without losing your rankings, and e-commerce stores.',
      l: [['Web & SaaS development', 'web-development.html'], ['E-commerce', 'ecommerce.html']] },
    { k: ['automation', 'automate', 'workflow', 'crm', 'zapier', 'n8n', 'make.com', 'process'],
      a: 'We automate repetitive work: lead follow-ups, CRM updates, reports, onboarding and other workflows, connected to the tools you already use.',
      l: [['Workflow automation', 'business-automation.html']] },
    { k: ['chatbot', 'agent', 'ai ', ' ai', 'whatsapp bot', 'assistant'],
      a: 'We build AI chatbots and AI agents for websites, WhatsApp and internal tools: answering customer questions, qualifying leads and booking calls. Not sure which you need? Our guide explains the difference.',
      l: [['AI agents & chatbots', 'ai-agents-chatbots.html'], ['Agent vs chatbot guide', 'ai-agent-vs-chatbot.html']] },
    { k: ['recruit', 'staffing', 'hiring', 'cv', 'resume', 'candidate', 'ats'],
      a: 'For recruitment and staffing agencies we automate CV intake and screening support, CRM/ATS updates, interview scheduling and candidate updates, with recruiters making the decisions.',
      l: [['Recruitment automation', 'recruitment-automation.html']] },
    { k: ['marketing', 'social', 'instagram', 'facebook', 'ads', 'linkedin', 'content', 'lead gen', 'leads'],
      a: 'We run social media, content, Google and Meta ads and B2B lead generation, all tracked against clear monthly goals.',
      l: [['Digital marketing', 'digital-marketing.html']] },
    { k: ['price', 'cost', 'charge', 'budget', 'package', 'fee', 'rate', 'how much', 'quote', 'kitne', 'paise'],
      a: 'We don\'t sell fixed packages. After a free discovery call we send a custom proposal based on what you actually need, so you only pay for work that moves your goals.',
      l: [['Book a free call', 'contact.html']], lead: true },
    { k: ['time', 'long', 'how soon', 'deadline', 'week', 'month'],
      a: 'A website or brand identity usually takes a few weeks; SEO usually shows movement within weeks and stronger results over one to three months. You get a clear timeline in the proposal.' },
    { k: ['where', 'location', 'based', 'office', 'pakistan', 'islamabad', 'country', 'usa', 'uk', 'uae', 'dubai', 'japan'],
      a: 'Raabta Digital is based in Islamabad, Pakistan. We work with businesses across Pakistan and with clients in the US, UK, UAE, Europe and Japan, with calls in your business hours.' },
    { k: ['who', 'founder', 'team', 'about', 'kashaf', 'minahil'],
      a: 'Raabta was founded by Kashaf Noor (AI, automation, development and marketing) and Minahil Noor (branding, identity and production).',
      l: [['About us', 'about.html']] },
    { k: ['client', 'portfolio', 'work', 'example', 'case'],
      a: 'We work with companies such as MedPhoenix RCM and CareAxis (US medical billing), CREA (Japan) and Arbotrix (Islamabad), shown on our site with their permission.' },
    { k: ['audit', 'free', 'review', 'check my'],
      a: 'Yes, we offer a free website and SEO audit. Share your website and email and we\'ll send you the top fixes we find.', lead: true },
    { k: ['contact', 'email', 'call', 'meeting', 'talk', 'human', 'person', 'book'],
      a: 'You can book a free discovery call on our contact page or email ' + EMAIL + '. Or leave your details here and the team will reply within one business day.',
      l: [['Contact page', 'contact.html']], lead: true }
  ];
  var CHIPS = ['SEO & AI search', 'Branding', 'Website', 'Pricing', 'Free audit', 'Talk to the team'];

  // ---------- UI ----------
  var css = document.createElement('style');
  css.textContent = [
    '.rb-btn{position:fixed;right:20px;bottom:20px;z-index:9998;width:60px;height:60px;border-radius:50%;border:0;background:#65001F;color:#fff;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center}',
    '.rb-btn:hover{background:#80002a}.rb-btn svg{width:28px;height:28px}',
    '.rb-tip{position:fixed;right:90px;bottom:32px;z-index:9998;background:#fff;color:#09090b;font:600 14px "DM Sans",system-ui,sans-serif;padding:10px 14px;box-shadow:0 8px 24px rgba(0,0,0,.35);max-width:220px}',
    '.rb-panel{position:fixed;right:20px;bottom:92px;z-index:9999;width:min(380px,calc(100vw - 24px));height:min(560px,calc(100vh - 120px));background:#111013;border:1px solid #2c282d;box-shadow:0 20px 60px rgba(0,0,0,.6);display:none;flex-direction:column;font:15px/1.5 "DM Sans",system-ui,sans-serif;color:#eee}',
    '.rb-panel.open{display:flex}',
    '.rb-head{display:flex;align-items:center;gap:10px;padding:14px 16px;background:#65001F;color:#fff}',
    '.rb-head b{font-family:Comfortaa,system-ui,sans-serif;font-size:16px;display:block}.rb-head small{opacity:.8;font-size:12px}',
    '.rb-x{margin-left:auto;background:none;border:0;color:#fff;font-size:24px;cursor:pointer;width:44px;height:44px}',
    '.rb-log{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px}',
    '.rb-m{max-width:86%;padding:10px 13px;white-space:pre-line}',
    '.rb-bot{background:#1d1a1e;border:1px solid #2c282d;align-self:flex-start}',
    '.rb-me{background:#E8456F;color:#09090b;align-self:flex-end}',
    '.rb-m a{color:#ff8fae}.rb-links{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}',
    '.rb-links a{border:1px solid #4a3a40;padding:4px 10px;text-decoration:none;color:#fff;font-size:13px}',
    '.rb-chips{display:flex;flex-wrap:wrap;gap:6px;padding:8px 16px 10px;background:#111013}',
    '.rb-chips button{border:1px solid #4a3a40;background:transparent;color:#f5f1f0;padding:7px 12px;min-height:36px;cursor:pointer;font:600 13px "DM Sans",system-ui,sans-serif}',
    '.rb-chips button:hover{border-color:#E8456F}',
    '.rb-panel .rb-form{display:flex;gap:8px;padding:12px;margin:0;border:0;border-top:1px solid #2c282d;background:#111013;box-shadow:none}',
    '.rb-form input{flex:1;min-height:44px;padding:0 12px;background:#1d1a1e;border:1px solid #3a343b;color:#fff;font:15px "DM Sans",system-ui,sans-serif}',
    '.rb-form button{min-width:52px;min-height:44px;border:0;background:#E8456F;color:#09090b;font-weight:700;cursor:pointer}',
    '.rb-note{font-size:11px;color:#9a9396;padding:0 16px 8px}',
    '@media(max-width:700px){.rb-btn{bottom:78px;right:14px}.rb-panel{right:12px;bottom:146px}.rb-tip{display:none}}'
  ].join('');
  document.head.appendChild(css);

  var btn = el('button', 'rb-btn', '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>');
  btn.setAttribute('aria-label', 'Chat with the Raabta assistant'); btn.setAttribute('aria-expanded', 'false');
  var panel = el('div', 'rb-panel'); panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Raabta assistant');
  panel.innerHTML = '<div class="rb-head"><div><b>Raabta assistant</b><small>Automated helper · the team replies by email</small></div><button class="rb-x" aria-label="Close chat">×</button></div>' +
    '<div class="rb-log" aria-live="polite"></div><div class="rb-chips"></div>' +
    '<form class="rb-form"><label class="sr" style="position:absolute;left:-9999px" for="rb-in">Your message</label><input id="rb-in" autocomplete="off" placeholder="Ask about SEO, branding, websites…"><button type="submit" aria-label="Send">→</button></form>' +
    '<div class="rb-note">Details you share go to the Raabta team only, to reply to you.</div>';
  document.body.appendChild(btn); document.body.appendChild(panel);
  var log = panel.querySelector('.rb-log'), chips = panel.querySelector('.rb-chips'), form = panel.querySelector('.rb-form'), input = panel.querySelector('input');

  var tip = null;
  try { if (!sessionStorage.getItem('rb_tip')) setTimeout(function () { if (panel.classList.contains('open')) return; tip = el('div', 'rb-tip', 'Need more customers from Google? Ask me anything.'); document.body.appendChild(tip); sessionStorage.setItem('rb_tip', '1'); setTimeout(function () { tip && tip.remove(); }, 9000); }, 12000); } catch (e) {}

  var started = false, lead = null; // lead = {step, name, email}
  btn.addEventListener('click', function () { toggle(!panel.classList.contains('open')); });
  panel.querySelector('.rb-x').addEventListener('click', function () { toggle(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('open')) toggle(false); });
  form.addEventListener('submit', function (e) { e.preventDefault(); var t = input.value.trim(); if (!t) return; input.value = ''; handle(t); });
  document.querySelectorAll('[data-open-chat]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); toggle(true); }); });

  function toggle(open) {
    panel.classList.toggle('open', open); btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (tip) { tip.remove(); tip = null; }
    if (open) {
      if (!started) { started = true; track('chat_open', { page: location.pathname });
        say('Hi! I\'m Raabta\'s automated assistant. I can answer questions about SEO, branding, websites and AI automation, or pass your details to the team.\nWhat are you looking for?'); setChips(CHIPS); }
      setTimeout(function () { input.focus(); }, 50);
    } else btn.focus();
  }
  function el(tag, cls, html) { var x = document.createElement(tag); x.className = cls; if (html) x.innerHTML = html; return x; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function say(text, links) {
    var m = el('div', 'rb-m rb-bot'); m.textContent = text;
    if (links && links.length) { var w = el('div', 'rb-links'); links.forEach(function (l) { var a = document.createElement('a'); a.href = l[1]; a.textContent = l[0] + ' →'; w.appendChild(a); }); m.appendChild(w); }
    log.appendChild(m); log.scrollTop = log.scrollHeight;
  }
  function me(text) { var m = el('div', 'rb-m rb-me'); m.textContent = text; log.appendChild(m); log.scrollTop = log.scrollHeight; }
  function setChips(list) { chips.innerHTML = ''; list.forEach(function (c) { var b = el('button', ''); b.type = 'button'; b.textContent = c; b.addEventListener('click', function () { handle(c); }); chips.appendChild(b); }); log.scrollTop = log.scrollHeight; }

  function startLead(reason) {
    lead = { step: 'name', reason: reason || '' };
    say('Happy to connect you with the team. What\'s your name?'); setChips([]);
  }
  function handle(t) {
    me(t);
    var low = t.toLowerCase();
    if (lead) return leadStep(t);
    if (/talk to the team|book|call|contact|human|person/.test(low)) return startLead('Wants to talk to the team');
    if (low === 'free audit' || /audit/.test(low)) { lead = { step: 'site', reason: 'Free website & SEO audit' }; say('Great: a free website & SEO audit. What\'s your website address?'); setChips([]); return; }
    var best = null, score = 0;
    KB.forEach(function (it) { var s = 0; it.k.forEach(function (w) { if ((' ' + low + ' ').indexOf(w) > -1) s += w.length > 3 ? 2 : 1; }); if (s > score) { score = s; best = it; } });
    if (best) {
      say(best.a, best.l);
      if (best.lead) setTimeout(function () { say('Want the team to get back to you? Tap "Talk to the team".'); setChips(['Talk to the team', 'Free audit', 'Pricing']); }, 400);
      else setChips(['Talk to the team', 'Free audit', 'Pricing']);
    } else {
      say('I\'m not sure about that one, but the team can help. You can email ' + EMAIL + ' or leave your details here.', [['Contact page', 'contact.html']]);
      setChips(['Talk to the team'].concat(CHIPS.slice(0, 4)));
    }
  }
  function leadStep(t) {
    if (lead.step === 'site') { lead.site = t; lead.step = 'name'; say('Thanks! And your name?'); return; }
    if (lead.step === 'name') { lead.name = t.slice(0, 120); lead.step = 'email'; say('Nice to meet you, ' + lead.name + '. What\'s the best email to reach you?'); return; }
    if (lead.step === 'email') {
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(t)) { say('That email doesn\'t look right. Could you check it?'); return; }
      lead.email = t; lead.step = 'msg'; say('And in a line or two, what do you need help with?'); return;
    }
    if (lead.step === 'msg') { lead.msg = t; send(); }
  }
  function send() {
    var fd = new FormData();
    fd.append('name', lead.name); fd.append('email', lead.email); fd.append('website', lead.site || '');
    fd.append('services', 'Chatbot lead' + (lead.reason ? ': ' + lead.reason : ''));
    fd.append('msg', lead.msg + '\n\n(Sent from the website chat on ' + location.pathname + ')');
    fd.append('ts', String(loadedAt)); fd.append('hp_website', '');
    say('Sending your details…');
    fetch('contact.php', { method: 'POST', body: fd, headers: { 'Accept': 'application/json', 'X-Requested-With': 'fetch' } })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.ok, j: j }; }); })
      .then(function (res) {
        if (res.ok) { track('generate_lead', { form: 'chatbot', reason: lead.reason || '(none)' }); say('Done! The Raabta team will reply to ' + lead.email + ' within one business day. Anything else I can help with?'); setChips(CHIPS.slice(0, 4)); lead = null; }
        else { say((res.j && res.j.message) || ('Sorry, that didn\'t go through. Please email ' + EMAIL + '.')); lead.step = 'msg'; }
      })
      .catch(function () { say('Network problem. Please try again, or email ' + EMAIL + '.'); lead.step = 'msg'; });
  }
})();
