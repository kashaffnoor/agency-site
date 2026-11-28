// ===== EDIT YOUR AGENCY DETAILS HERE =====
const CONFIG = {
  brand: 'Raabta',             // agency name (shown in logo, footer, title)
  tagline: 'Connecting brands with people',
  email: 'hello@raabta.agency',
  phone: '+92 300 1234567',
  location: 'Islamabad, Pakistan · Worldwide'
};
// =========================================

{
  const setAll = (sel, v) => document.querySelectorAll(sel).forEach(e => e.textContent = v);
  setAll('[data-brand]', CONFIG.brand);
  setAll('[data-initial]', CONFIG.brand.charAt(0).toUpperCase());
  setAll('[data-email]', CONFIG.email);
  setAll('[data-phone]', CONFIG.phone);
  setAll('[data-location]', CONFIG.location);
  setAll('[data-tagline]', CONFIG.tagline);
  document.getElementById('yr').textContent = new Date().getFullYear();
  document.title = CONFIG.brand + ' | Marketing, Branding & AI Agency';

  // tickers
  const T1 = ['Digital marketing', 'Branding', 'E-commerce', 'AI agents', 'Chatbots', 'SaaS tools'];
  const T2 = ['Google ads', 'Meta ads', 'SEO / AEO', 'Shopify', 'Web design', 'Automation'];
  const row = a => [...a, ...a, ...a, ...a].map(t => `<span>${t}</span>`).join('');
  document.getElementById('t1').innerHTML = row(T1);
  document.getElementById('t2').innerHTML = row(T2);

  // services
  const I = {
    mkt: '<path d="M3 11v4l12 5V6L3 11z"/><path d="M15 9a4 4 0 0 1 0 8"/><path d="M6 15l1.5 6h3L9 16"/>',
    brand: '<path d="M12 2l3 6.5 7 .9-5.2 4.8 1.4 7L12 17.8 5.8 21.2l1.4-7L2 9.4l7-.9z"/>',
    ecom: '<path d="M2 3h3l3 13h12l2.5-9H7"/><circle cx="10" cy="20.5" r="1.3"/><circle cx="18" cy="20.5" r="1.3"/>',
    agent: '<rect x="4" y="7" width="16" height="13" rx="3"/><path d="M9 13h.01M15 13h.01M12 3v4M9 17h6"/>',
    chat: '<path d="M4 4h16v12H9l-5 4z"/><path d="M8 10h8"/>',
    saas: '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 9l-2.5 2L8 13M16 9l2.5 2L16 13M13 8l-2 6M8 21h8"/>'
  };
  const S = [
    ['mkt', 'Digital marketing', 'Ads, social media and SEO that bring the right customers to your door.', ['Google & Meta ads', 'Social media management', 'SEO / AEO / GEO']],
    ['brand', 'Branding & design', 'A brand identity people remember, with creatives that stay on brand.', ['Logo & visual identity', 'Brand guidelines', 'Ad creatives & video']],
    ['ecom', 'E-commerce', 'High-converting online stores plus the marketing to keep orders flowing.', ['Shopify & WooCommerce', 'Product listings', 'Store growth ads']],
    ['agent', 'AI agents', 'Smart agents that qualify leads, follow up and handle repetitive work.', ['Lead qualification', 'Workflow automation', 'CRM integration']],
    ['chat', 'AI chatbots', 'Website and WhatsApp chatbots trained on your own business content.', ['Website chatbot', 'WhatsApp bot', 'RAG knowledge base']],
    ['saas', 'SaaS & custom tools', 'Dashboards, web apps and SaaS products built around how you work.', ['Custom web apps', 'Analytics dashboards', 'APIs & integrations']]
  ];
  document.getElementById('svcs').innerHTML = S.map((s, i) =>
    `<article class="svc rv"><span class="n">0${i + 1}</span><div class="ic"><svg viewBox="0 0 24 24">${I[s[0]]}</svg></div><h3>${s[1]}</h3><p>${s[2]}</p><ul>${s[3].map(x => `<li>${x}</li>`).join('')}</ul></article>`).join('');

  // work (sample cards with SVG art)
  const art = [
    `<rect width="400" height="300" fill="#0d0d0d"/><circle cx="200" cy="150" r="90" fill="#6d001a"/><text x="200" y="168" text-anchor="middle" font-family="Urbanist" font-weight="800" font-size="54" fill="#fff">Aa</text><rect x="40" y="40" width="60" height="60" fill="none" stroke="#d4213d" stroke-width="2"/><rect x="300" y="200" width="60" height="60" fill="#fff"/>`,
    `<rect width="400" height="300" fill="#6d001a"/><rect x="70" y="50" width="260" height="200" rx="10" fill="#0d0d0d"/><rect x="90" y="72" width="100" height="10" rx="5" fill="#3a3636"/><rect x="90" y="96" width="220" height="80" fill="#1e1b1b"/><rect x="90" y="190" width="66" height="40" fill="#d4213d"/><rect x="166" y="190" width="66" height="40" fill="#1e1b1b"/><rect x="242" y="190" width="68" height="40" fill="#1e1b1b"/>`,
    `<rect width="400" height="300" fill="#161414"/><rect x="60" y="60" width="200" height="54" rx="27" fill="#2a2727"/><rect x="80" y="80" width="140" height="14" rx="7" fill="#6a6464"/><rect x="140" y="130" width="200" height="54" rx="27" fill="#6d001a"/><rect x="160" y="150" width="140" height="14" rx="7" fill="#fff"/><rect x="60" y="200" width="160" height="54" rx="27" fill="#2a2727"/><rect x="80" y="220" width="100" height="14" rx="7" fill="#6a6464"/>`
  ];
  const W = [['Branding', 'Brand identity design', 0], ['E-commerce', 'Online store launch', 1], ['AI chatbot', 'Customer support bot', 2]];
  document.getElementById('works').innerHTML = W.map(w =>
    `<article class="wk rv"><div class="pic"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${art[w[2]]}</svg></div><div class="meta"><div><small>${w[0]}</small><h3>${w[1]}</h3></div><a class="go" href="#contact" aria-label="Start a project like ${w[1]}">↗</a></div></article>`).join('');

  // process
  const ST = [
    ['Discovery', 'A free call to learn your business, audience, competitors and goals.'],
    ['Strategy', 'A clear plan with channels, timeline and budget that fits you.'],
    ['Build & launch', 'We design, develop and launch your brand, store, ads or AI system.'],
    ['Grow & report', 'We test, improve and report every month so results keep growing.']
  ];
  document.getElementById('steps').innerHTML = ST.map((s, i) => `<div class="st rv"><em>0${i + 1}</em><h3>${s[0]}</h3><p>${s[1]}</p></div>`).join('');

  // pricing (sample)
  const P = [
    ['Starter plan', '$299', 'For new brands getting online', ['Brand kit (logo, colors, fonts)', '12 social posts / month', '1 ad platform setup', 'Monthly report'], 0],
    ['Growth plan', '$799', 'For businesses ready to scale', ['Everything in Starter', 'Google + Meta ads management', 'SEO for 10 pages', 'AI website chatbot', 'Bi-weekly strategy calls'], 1],
    ['AI & custom', 'Custom', 'For automation and products', ['AI agents for your workflow', 'WhatsApp & CRM integrations', 'Custom SaaS or dashboard', 'Dedicated project manager'], 0]
  ];
  document.getElementById('plans').innerHTML = P.map(p =>
    `<div class="pl ${p[4] ? 'hot' : ''} rv">${p[4] ? '<span class="tag">Most popular</span>' : ''}<h4>${p[0]}</h4><div class="pr">${p[1]} ${p[1] === 'Custom' ? '' : '<small>/ month</small>'}</div><p>${p[2]}</p><ul>${p[3].map(x => `<li>${x}</li>`).join('')}</ul><a class="btn" href="#contact">Choose plan <span class="arr">↗</span></a></div>`).join('');

  // blog (sample titles)
  const B = [['AI', 'How AI chatbots turn website visitors into leads'], ['Marketing', 'Google vs Meta ads: where should a new brand start?'], ['E-commerce', 'Five fixes that make an online store sell more']];
  document.getElementById('posts').innerHTML = B.map(b => `<article class="po rv"><span class="tg">${b[0]}</span><h3>${b[1]}</h3><a href="#blog">Read more ↗</a></article>`).join('');

  // team (dummy)
  const person = (c) => `<svg viewBox="0 0 300 315" aria-hidden="true"><circle cx="150" cy="120" r="56" fill="${c}"/><path d="M50 315c0-70 45-120 100-120s100 50 100 120z" fill="${c}"/><circle cx="230" cy="60" r="70" fill="#d4213d" opacity=".12"/></svg>`;
  const TM = [['Founder Name', 'Co-founder & CEO', 'Strategy & client growth'], ['Founder Name', 'Co-founder & CTO', 'AI agents & SaaS builds'], ['Team Member', 'Creative Lead', 'Branding & design'], ['Team Member', 'Performance Marketer', 'Google & Meta ads']];
  document.getElementById('teamGrid').innerHTML = TM.map((t, i) => `<div class="mem rv"><div class="ph">${person(i % 2 ? '#3a3636' : '#6d001a')}<b>${t[1]}</b></div><div class="in"><h3>${t[0]}</h3><p>${t[2]}</p></div></div>`).join('');

  // reviews (dummy)
  const RV = [['They rebuilt our brand and ran our Meta ads. Our enquiries went up within the first month.', 'Client Name', 'Owner, Clothing Brand'], ['The WhatsApp chatbot now answers most customer questions for us, even at night.', 'Client Name', 'Manager, Healthcare Clinic'], ['Clear communication, fast delivery and a store that finally looks premium.', 'Client Name', 'Founder, Skincare Store']];
  document.getElementById('revs').innerHTML = RV.map(r => `<article class="rev rv"><div class="q">“</div><div class="stars">★★★★★</div><p>${r[0]}</p><div class="who"><div class="av">${r[1][0]}</div><div><b>${r[1]}</b><span>${r[2]}</span></div></div></article>`).join('');

  document.getElementById('fs').innerHTML = '<option value="">Select a service</option>' + S.map(s => `<option>${s[1]}</option>`).join('') + '<option>Not sure yet</option>';

  // mobile menu
  const m = document.getElementById('menu'), l = document.getElementById('links');
  m.addEventListener('click', () => { const o = l.classList.toggle('open'); m.setAttribute('aria-expanded', o); });
  l.addEventListener('click', e => { if (e.target.tagName === 'A') { l.classList.remove('open'); m.setAttribute('aria-expanded', 'false'); } });

  // contact form (demo — connect to Formspree / EmailJS to receive messages)
  const f = document.getElementById('form'), ok = document.getElementById('ok');
  const validEmail = v => /^\S+@\S+\.\S+$/.test(v);
  f.addEventListener('submit', e => {
    e.preventDefault(); ok.style.display = 'block';
    const n = f.elements.name.value.trim(), em = f.elements.email.value.trim();
    if (!n || !validEmail(em)) { ok.textContent = 'Please add your name and a valid email.'; return; }
    ok.textContent = 'Thanks ' + n + '! This is a demo form. Connect it to email or a CRM to receive messages.';
    f.reset();
  });
  document.getElementById('nlb').addEventListener('click', () => {
    const v = document.getElementById('nle').value.trim();
    document.getElementById('nlm').textContent = validEmail(v) ? 'Thanks! (demo, connect to Mailchimp to collect emails)' : 'Please enter a valid email.';
  });

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { threshold: .1 });
  document.querySelectorAll('.rv').forEach(r => io.observe(r));
}
