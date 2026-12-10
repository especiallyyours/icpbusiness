"""Build the ICP Business services page.

    python3 build.py && npx tailwindcss ...   (or simply: npm run build)

Content lives in data/services.json and in the lists below; layout in src/page.html;
behaviour in src/app.js; styles in src/site.css (+ Tailwind utilities); diagrams in src/way_art.py.
Lucide icons are inlined at build time (tools/icons.js), so no icon library is loaded in the browser.
"""
import json, html
import os, re, subprocess

# ---- site settings --------------------------------------------------------------
# SITE_URL: the page's final public address, e.g. 'https://www.icpbusiness.com/'.
#   Leave empty until the domain is decided: canonical, og:url and the sitemap are then left out.
SITE_URL = 'https://www.icpbusiness.com/'
# ANALYTICS_TOKEN: Cloudflare Web Analytics site token (dashboard > Web Analytics > Add site).
#   Leave empty if analytics is switched on automatically by Cloudflare for the domain.
ANALYTICS_TOKEN = ''
# BOOKING_URL: Google Calendar appointment page for the free 15-minute call. Empty = buttons go to #contact.
BOOKING_URL = 'https://calendar.app.google/ox4RgCN6UPQwSh3u9'
# -------------------------------------------------------------------------------
# Google Form behind the contact form (answers land in the form's responses / linked sheet).
# Field ids come from the live form; if a question is deleted and re-added in Google Forms, its id changes.
FORM_ID = '1FAIpQLSdx7QHOT12nEcUJ63YMR3TiroSWmnVpkUUzFIvc70qzSJ0ljA'
FORM_FIELDS = {'name': 1797467653, 'email': 1788472824, 'company': 2128661066, 'url': 362847894, 'phone': 345830110,
               'country': 1674754949, 'services': 135283238, 'platform': 750980320, 'message': 1953925240}
FORM_PLATFORMS = ['Shopify', 'WooCommerce', 'BigCommerce', 'WordPress', 'Amazon / marketplaces']
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/'
S = json.load(open(ROOT + 'data/services.json'))
VIS = open(ROOT + 'src/hero-visual.html').read()
exec(open(ROOT + 'src/way_art.py').read())
ARTS = [WAY_ART[k] for k in ('task', 'project', 'ongoing', 'whitelabel')]
esc = lambda s: html.escape(s, quote=True)
cap = lambda s: s[0].upper() + s[1:]

ICON = {'01': 'package', '02': 'code-xml', '03': 'megaphone', '04': 'boxes', '05': 'workflow', '06': 'bar-chart-3',
        '07': 'store', '08': 'factory', '09': 'settings-2'}
CAT = {'storefront': 'Store & operations', 'growth': 'Growth & data', 'systems': 'Systems & AI', 'sourcing': 'Sourcing & suppliers'}
# span (of 12 columns on desktop), card description, highlight tags (featured cards only)
BENTO = {'01': (6, 'Keep product catalogs accurate and searchable, and store operations running smoothly on Shopify, BigCommerce and WooCommerce.', ['Listing creation', 'Product page SEO', 'Variant setup', 'Bulk upload', 'Catalog cleanup']),
         '02': (6, 'Build, improve and maintain high-converting storefronts on Shopify, BigCommerce, WordPress and WooCommerce.', ['Advanced Shopify', 'Theme customization', 'Platform migration', 'Speed optimization']),
         '03': (6, 'Paid ads, social, creative, video, SEO and email, planned and run as one marketing function.', ['Paid ads & social', 'Creative & design', 'Video & AI creative', 'SEO & local SEO', 'Email & SMS']),
         '04': (6, 'Zoho and ERPNext implementations, warehouse management, project tracking and product data, from process mapping to training.', ['Zoho', 'ERPNext', 'WMS setup', 'Data migration', 'Training']),
         '05': (4, 'Connect your store, marketplaces, ERP and CRM, and automate repetitive work with AI.', []),
         '06': (4, 'GA4, Tag Manager, Looker Studio, Power BI and funnel drop-off analysis.', []),
         '07': (4, 'Amazon A+ content, Walmart, eBay and Etsy listings, and Amazon PPC.', []),
         '08': (6, 'Supplier shortlists, quote comparisons, vendor management and category trend research.', ['Product research', 'Supplier comparison', 'Vendor management', 'Market trends']),
         '09': (6, 'Orders, mail orders, returns and inventory, coordinated with your 3PL and suppliers every day.', ['Order processing', 'Returns and refunds', '3PL coordination', 'Inventory monitoring'])}
SPAN = {6: 'col-span-2 lg:col-span-6', 4: 'col-span-1 lg:col-span-4', 3: 'col-span-1 lg:col-span-3'}


def count(s): return sum(len(g['items']) for g in s['scope'])
# panel list: a heading row per group only where a service has several groups worth labelling (as before: Digital marketing)
def flat(s):
    out = []
    for g in s['scope']:
        if s['id'] == '03': out.append(['#', g['group']])
        out += [[t, d] for _, t, d in g['items']]
    return out
# ---------- mega menu (Services dropdown) ----------
mega = ''.join(f'''
              <a href="#services" data-sheet="{s['id']}" class="group flex gap-3 rounded-lg p-3 hover:bg-white/5">
                <span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-md border border-white/10 bg-white/5 text-sky-300 group-hover:border-sky-400/40"><i data-lucide="{ICON[s['id']]}" class="h-4 w-4"></i></span>
                <span><span class="block text-sm font-medium text-white">{esc(cap(s['title']))}</span><span class="mt-0.5 block text-[13px] leading-snug text-slate-400">{esc(s['summary'])}</span></span>
              </a>''' for s in S)

# ---------- bento cards ----------
def tile(s):
    span, desc, pills = BENTO[s['id']]
    big = span == 6
    pill_html = ('<div class="mt-5 hidden flex-wrap gap-1.5 lg:flex">' + ''.join(f'<span class="t-pill inline-flex items-center rounded-md border px-2 py-0.5 text-xs font-medium">{esc(p)}</span>' for p in pills) + '</div>') if pills else ''
    return f'''
        <article class="tile {SPAN[span]} group flex flex-col rounded-xl border p-4 shadow-sm lg:p-6" data-cat="{s['category']}" tabindex="0">
          <div class="flex items-start justify-between gap-3">
            <span class="t-icon flex {'h-10 w-10 lg:h-11 lg:w-11' if big else 'h-9 w-9 lg:h-10 lg:w-10'} items-center justify-center rounded-lg border"><i data-lucide="{ICON[s['id']]}" class="h-[18px] w-[18px] {'lg:h-5 lg:w-5' if big else ''}"></i></span>
            <span class="t-badge {'inline-flex' if big else 'hidden lg:inline-flex'} items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold">{CAT[s['category']]}</span>
          </div>
          <h3 class="t-title mt-3 font-semibold tracking-tight lg:mt-5 {'text-lg lg:text-2xl' if big else 'text-[15px] leading-snug lg:text-lg'}">{esc(cap(s['title']))}</h3>
          <p class="t-desc mt-2 text-sm leading-relaxed {'lg:max-w-xl lg:text-[15px]' if big else 'hidden lg:block'}">{esc(desc)}</p>
          {pill_html}
          <div class="t-foot mt-auto flex flex-col gap-2 pt-4 lg:flex-row lg:items-center lg:justify-between lg:pt-6">
            <span class="t-count inline-flex items-center gap-1.5 text-xs font-medium"><i data-lucide="list-checks" class="h-3.5 w-3.5"></i><span>{count(s)} items<span class="hidden lg:inline"> in scope</span></span></span>
            <button type="button" data-sheet="{s['id']}" class="t-btn inline-flex h-9 items-center justify-center gap-1 rounded-md px-3 text-sm font-medium">View scope<i data-lucide="chevron-right" class="h-4 w-4"></i></button>
          </div>
        </article>'''
tiles = ''.join(tile(s) for s in S)

# ---------- ways to work (vertical tabs) ----------
WAYS = [('target', 'Standalone tasks', 'One focused job in one discipline.', 'A catalog cleanup, a set of ad creatives, a GA4 audit.', 'Lightest commitment'),
        ('milestone', 'Defined projects', 'Milestone-based work with a clear finish line.', 'Store builds, platform migrations, email flows, BI dashboards.', 'Fixed scope and timeline'),
        ('refresh-cw', 'Ongoing management', 'A team that runs the work every month, with KPI reporting.', 'Store admin, paid media, SEO and reporting.', 'Monthly retainer'),
        ('layers', 'White-label partnership', "We deliver behind the scenes, under your agency's brand.", 'Agencies in the US, UK and Australia.', 'Deepest partnership')]
# extra detail per option: how it works, what you get, and at-a-glance facts (review before going live)
WAY_MORE = [
    {'steps': ['Send us the task and any files or access it needs', 'We confirm the scope, price and delivery date', 'We deliver, you review, we finish any agreed revisions'],
     'gets': ['A single, clearly defined deliverable', 'QA check before handover', 'Revision round agreed upfront'],
     'facts': [('Billing', 'Per task'), ('Typical length', 'Days to a few weeks'), ('Commitment', 'None after delivery')]},
    {'steps': ['We agree goals, scope and milestones in a written brief', 'Work is delivered milestone by milestone for your review', 'We launch, hand over and document everything'],
     'gets': ['Project plan with milestones', 'Progress updates at each milestone', 'Handover notes and a rollback plan where relevant'],
     'facts': [('Billing', 'By milestone'), ('Typical length', 'A few weeks to a few months'), ('Commitment', 'Until the project closes')]},
    {'steps': ['We agree the monthly scope, KPIs and access', 'A named team handles the work every month', 'You get regular reports and a monthly review'],
     'gets': ['A dedicated team that knows your store', 'Regular KPI reports', 'Priorities you can change each month'],
     'facts': [('Billing', 'Monthly retainer'), ('Typical length', 'Ongoing, month to month'), ('Commitment', 'Set when we agree terms')]},
    {'steps': ['You share the client brief and your brand guidelines', 'We do the work under your agency\'s name', 'You review and present it to your client as your own'],
     'gets': ['Unbranded deliverables in your format', 'Confidential, no direct client contact unless you ask', 'Capacity that scales with your pipeline'],
     'facts': [('Billing', 'Partner terms'), ('Typical length', 'Ongoing'), ('Commitment', 'Agreed per partnership')]},
]
# Stacked cards: each option is a sticky card; later cards slide over earlier ones.
THEME = [  # (card, text, muted, line, chip) — lighter commitment to deeper partnership
    ('bg-white border-slate-200', 'text-slate-900', 'text-slate-600', 'border-slate-200', 'bg-slate-50 border-slate-200'),
    ('bg-slate-50 border-slate-200', 'text-slate-900', 'text-slate-600', 'border-slate-200', 'bg-white border-slate-200'),
    ('bg-blue-50 border-blue-100', 'text-slate-900', 'text-slate-600', 'border-blue-100', 'bg-white border-blue-100'),
    ('bg-hero border-white/10', 'text-white', 'text-slate-400', 'border-white/10', 'bg-white/[.06] border-white/10'),
]
def stack_card(i, ic, t, d, ex, lvl):
    m = WAY_MORE[i]
    card, tx, mu, ln, chip = THEME[i]
    dark = i == 3
    num = 'bg-sky-400/15 text-sky-300' if dark else 'bg-blue-100 text-blue-700'
    steps = ''.join(f'<li class="flex gap-3"><span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold {num}">{n}</span><span class="text-sm leading-relaxed {mu}">{esc(x)}</span></li>' for n, x in enumerate(m['steps'], 1))
    gets = ''.join(f'<li class="flex gap-2.5"><i data-lucide="circle-check" class="mt-0.5 h-4 w-4 shrink-0 {"text-sky-300" if dark else "text-emerald-500"}"></i><span class="text-sm leading-relaxed {mu}">{esc(x)}</span></li>' for x in m['gets'])
    facts = ''.join(f'<div class="rounded-lg border px-3 py-2.5 {chip}"><dt class="text-xs {mu}">{k}</dt><dd class="mt-0.5 text-sm font-semibold {tx}">{v}</dd></div>' for k, v in m['facts'])
    art = ARTS[i] if not dark else ARTS[i]
    return f'''
          <article class="stack-card sticky rounded-2xl border p-6 shadow-[0_-12px_40px_-24px_rgba(15,23,42,.35)] lg:p-8 {card}" style="top:{96 + i * 22}px" data-stack="{i}">
            <div class="flex items-start justify-between gap-6">
              <div class="max-w-xl">
                <p class="flex items-center gap-2 text-xs font-semibold {'text-sky-300' if dark else 'text-blue-600'}"><i data-lucide="{ic}" class="h-4 w-4"></i>{lvl}</p>
                <h3 class="mt-2 text-2xl font-bold tracking-tight {tx}">{t}</h3>
                <p class="mt-2 text-[15px] leading-relaxed {mu}">{d} <span class="font-medium {tx}">Good for:</span> {ex}</p>
              </div>
              <div class="hidden w-[220px] shrink-0 rounded-xl border px-4 py-2 lg:block {'border-white/10 bg-white' if dark else chip}">{art}</div>
            </div>
            <div class="mt-6 grid gap-6 border-t pt-6 lg:grid-cols-[1fr_1fr_260px] lg:gap-8 {ln}">
              <div><p class="text-sm font-semibold {tx}">How it works</p><ol class="mt-3 space-y-2.5">{steps}</ol></div>
              <div><p class="text-sm font-semibold {tx}">What you get</p><ul class="mt-3 space-y-2.5">{gets}</ul></div>
              <div class="flex flex-col">
                <dl class="grid gap-2">{facts}</dl>
                <a href="#contact" class="mt-3 inline-flex h-10 items-center justify-center gap-2 rounded-md px-4 text-sm font-medium {'bg-white text-slate-900 hover:bg-slate-100' if dark else 'bg-slate-900 text-white hover:bg-slate-800'}">Discuss this option<i data-lucide="arrow-right" class="h-4 w-4"></i></a>
              </div>
            </div>
          </article>'''
stack_cards = ''.join(stack_card(i, *w) for i, w in enumerate(WAYS))
stack_steps = ''.join(f'''
            <li><a href="#stack-{i}" data-stack-link="{i}" class="stack-step flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium"><span class="s-dot flex h-7 w-7 items-center justify-center rounded-full border"><i data-lucide="{ic}" class="h-3.5 w-3.5"></i></span>{t}</a></li>''' for i, (ic, t, d, ex, lvl) in enumerate(WAYS))

REVIEWS = [
    ('Custom software', 'ICP Business delivered a customized software tool that streamlined our workflow and reduced manual errors by 40%. Their development team truly understands client needs.', 'GR', 'Gregg Rubin', 'CTO, INTLCAP'),
    ('Digital marketing', 'Their strategies are data-driven and results-oriented. We saw a 60% increase in online engagement within three months.', 'UK', 'U R Krishna', 'Marketing Lead, BellaTrendz'),
    ('Process automation', 'Thanks to ICP, we now operate with greater efficiency and clarity. Their process automation and data entry services have saved us time and resources every quarter.', 'SG', 'Santosh Gadaley', 'Admin Head, Global Information Technology'),
    ('Global operations', 'Their ability to support our operations across time zones without missing a beat made ICP a trusted partner in our global strategy.', 'AP', 'Alina Palacios', 'Operations, Med Screen Labs'),
    ('IT infrastructure', 'ICP Business has been instrumental in managing our IT infrastructure. Their responsive support helps us maintain smooth operations.', 'BL', 'Blake Lane C', 'Operations Manager, STP Brokerage'),
]
stars = ''.join('<i data-lucide="star" class="h-3.5 w-3.5 fill-amber-400 text-amber-400"></i>' for _ in range(5))
reviews = ''.join(f'''
          <figure class="review flex w-[86%] shrink-0 snap-start flex-col rounded-xl border border-slate-200 bg-white p-5 shadow-sm sm:w-[calc((100%-16px)/2)] lg:w-[calc((100%-32px)/3)]">
            <div class="flex items-center justify-between gap-2"><div class="flex gap-0.5">{stars}</div><span class="rounded-full bg-slate-100 px-2 py-0.5 text-[11px] font-semibold text-slate-600">{tag}</span></div>
            <blockquote class="mt-3 text-sm leading-relaxed text-slate-700">“{esc(q)}”</blockquote>
            <figcaption class="mt-auto flex items-center gap-2.5 pt-4">
              <span class="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-blue-600 to-indigo-600 text-xs font-semibold text-white">{ini}</span>
              <span class="min-w-0 text-[13px] leading-tight"><span class="block font-semibold text-slate-900">{n}</span><span class="block truncate text-slate-500">{r}</span></span>
            </figcaption>
          </figure>''' for tag, q, ini, n, r in REVIEWS)

# mobile hero visual: the six areas as a compact grid
AREAS = [('code-xml', 'Development'), ('image', 'Creative & AI'), ('megaphone', 'Marketing'), ('bar-chart-3', 'Analytics'), ('search', 'SEO'), ('box', 'Operations')]
mobile_visual = ''.join(f'''<div class="flex flex-col items-center gap-1.5 rounded-lg border border-white/10 bg-white/[.04] py-3"><i data-lucide="{ic}" class="h-5 w-5 text-sky-300"></i><span class="text-[12px] font-medium text-slate-300">{lb}</span></div>''' for ic, lb in AREAS)
mobile_services = ''.join(f'''<a href="#services" data-sheet="{s['id']}" class="flex items-center gap-3 py-2.5 text-[15px] text-slate-300"><i data-lucide="{ICON[s['id']]}" class="h-4 w-4 text-sky-300"></i>{esc(cap(s['title']))}</a>''' for s in S)

sheet_data = {s['id']: {'cat': CAT[s['category']], 'icon': ICON[s['id']], 'title': cap(s['title']), 'summary': s['summary'],
                        'scope': flat(s),
                        'platforms': s['platforms'], 'deliverables': s['deliverables']} for s in S}

LOGO = '<svg width="30" height="27" viewBox="0 0 36 32" fill="none" aria-hidden="true"><path d="M4 6L16 26L11 26L0 8L4 6Z" fill="#0F7FD6"/><path d="M12 4L24 26L18 26L7 6L12 4Z" fill="#3FD0F0"/><path d="M21 4L33 16L21 28L17 24L25 16L17 8L21 4Z" fill="#14B8CF"/></svg>'

ICONS_HEAD = ('<link rel="icon" href="favicon.ico" sizes="48x48">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
              '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<link rel="manifest" href="site.webmanifest">')
abs_url = lambda path: (SITE_URL.rstrip('/') + '/' + path) if SITE_URL else path
TITLE = 'ICP Business'
DESC = ('Development, creative, marketing, SEO, analytics and operations for ecommerce brands, run by one integrated team at '
        'ICP Business. Serving retailers, D2C brands and agencies in the US, UK and Australia.')
ORG = {
    '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'ICP Business',
    'url': 'https://www.icpbusiness.com/', 'logo': abs_url('icon-512.png'), 'image': abs_url('og-image.jpg'),
    'email': 'info@icpsolutions.in', 'telephone': '+91-40-29329474',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Module-A2, Quadrant-2, Fifth Floor, Cyber Towers, Hitec City',
                'addressLocality': 'Hyderabad', 'addressRegion': 'Telangana', 'postalCode': '500081', 'addressCountry': 'IN'},
    'areaServed': ['US', 'GB', 'AU'],
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services',
                        'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': cap(s['title']), 'description': s['summary']}} for s in S]},
}
head = [ICONS_HEAD,
        f'<meta property="og:type" content="website">', f'<meta property="og:site_name" content="ICP Business">',
        f'<meta property="og:title" content="{esc(TITLE)}">', f'<meta property="og:description" content="{esc(DESC)}">',
        f'<meta property="og:image" content="{abs_url("og-image.jpg")}">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="We run. You grow. ICP Business.">',
        '<meta name="twitter:card" content="summary_large_image">']
if SITE_URL:
    head += [f'<link rel="canonical" href="{SITE_URL}">', f'<meta property="og:url" content="{SITE_URL}">']
head.append('<script type="application/ld+json">' + json.dumps(ORG, ensure_ascii=False) + '</script>')
if ANALYTICS_TOKEN:
    head.append(f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{ANALYTICS_TOKEN}"}}\'></script>')

form_services = ''.join(f'<label class="opt"><input type="checkbox" name="services" value="{esc(t)}"><span>{esc(t)}</span></label>'
                        for t in [cap(s['title']) for s in S] + ['Not sure yet'])
form_platforms = ''.join(f'<label class="opt opt-pill"><input type="radio" name="platform" value="{esc(p)}"><span>{esc(p)}</span></label>' for p in FORM_PLATFORMS + ['Other'])
page = open(ROOT + 'src/page.html').read()
page = page.replace('{{HEAD_EXTRA}}', '\n'.join(head))
for k, v in {'MEGA': mega, 'TILES': tiles, 'STACK_CARDS': stack_cards, 'STACK_STEPS': stack_steps, 'REVIEWS': reviews,
             'VISUAL': VIS, 'MOBILE_VISUAL': mobile_visual, 'MOBILE_SERVICES': mobile_services, 'LOGO': LOGO,
             'FORM_SERVICES': form_services, 'FORM_PLATFORMS': form_platforms,
             'BOOK': (f'href="{BOOKING_URL}" target="_blank" rel="noopener"' if BOOKING_URL else 'href="#contact"')}.items():
    page = page.replace('{{' + k + '}}', v)
assert '{{' not in page, re.findall(r'\{\{\w+\}\}', page)

# ---- inline Lucide icons: <i data-lucide="name" class="..."></i> -> <svg ...>
ICON_RE = re.compile(r'<i data-lucide="([a-z0-9-]+)"(?: class="([^"]*)")?([^>]*)></i>')
app = open(ROOT + 'src/app.js').read()
runtime = ({'x', 'menu', 'circle-check', 'check'} | set(ICON.values()) | set(re.findall(r'data-lucide="([a-z0-9-]+)"', app))) - {'name'}
names = sorted(set(m.group(1) for m in ICON_RE.finditer(page)) | runtime)
svg = json.loads(subprocess.run(['node', ROOT + 'tools/icons.js'], input=json.dumps(names), capture_output=True, text=True, check=True).stdout)
assert all(n in svg for n in names), [n for n in names if n not in svg]
def to_svg(m):
    n, cls, extra = m.group(1), m.group(2) or '', m.group(3) or ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-{n} {cls}"{extra} aria-hidden="true">{svg[n]}</svg>')
page = ICON_RE.sub(to_svg, page)
nf = open(ROOT + 'src/404.html').read().replace('{{ICONS}}', ICONS_HEAD).replace('{{LOGO}}', LOGO)
names_404 = sorted(set(m.group(1) for m in ICON_RE.finditer(nf)) - set(svg))
if names_404:
    svg.update(json.loads(subprocess.run(['node', ROOT + 'tools/icons.js'], input=json.dumps(names_404), capture_output=True, text=True, check=True).stdout))
nf = ICON_RE.sub(to_svg, nf)

os.makedirs(ROOT + 'dist', exist_ok=True)
open(ROOT + 'src/index.html', 'w').write(page)   # Tailwind scans this
open(ROOT + 'src/404.built.html', 'w').write(nf)
open(ROOT + 'src/robots.txt', 'w').write('User-agent: *\nAllow: /\n' + (f'\nSitemap: {SITE_URL.rstrip("/")}/sitemap.xml\n' if SITE_URL else ''))
if SITE_URL:
    open(ROOT + 'src/sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE_URL}</loc></url>\n</urlset>\n')
elif os.path.exists(ROOT + 'src/sitemap.xml'):
    os.remove(ROOT + 'src/sitemap.xml')
if not SITE_URL:
    print('note: SITE_URL is empty, so canonical, og:url and sitemap.xml are left out')
open(ROOT + 'src/script.js', 'w').write(
    '/* Generated by build.py — edit src/app.js and data/services.json */\n'
    'window.LEAD_FORM = ' + json.dumps({'id': FORM_ID, 'f': FORM_FIELDS, 'book': BOOKING_URL}) + ';\n' +
    'window.SERVICE_DATA = ' + json.dumps(sheet_data, ensure_ascii=False) + ';\n'
    'window.ICON_SVG = ' + json.dumps({n: svg[n] for n in sorted(runtime)}) + ';\n' + app)
print('built', len(page), 'chars,', len(names), 'icons')

# ---- stylesheet entry: font + Tailwind layers + component rules (src/site.css)
open(ROOT + 'src/input.css', 'w').write(
    "/* Generated by build.py — edit src/site.css */\n"
    "@font-face { font-family: 'Inter'; font-style: normal; font-weight: 100 900; font-display: swap; src: url('fonts/inter-var.woff2') format('woff2'); }\n\n"
    "@tailwind base;\n@tailwind components;\n@tailwind utilities;\n\n" + open(ROOT + 'src/site.css').read())
