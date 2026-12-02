#!/usr/bin/env python3
"""Builds the static website into ./dist  —  run:  python3 build.py"""
import json, os, shutil, html, math, datetime
from site_config import *
from content import SERVICES, REGIONS, GALLERY, HOME_WORK, HOME_FAQS, POSTS

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
def load_json(name, default):
    p = os.path.join(DATA, name)
    if os.path.exists(p):
        try: return json.load(open(p))
        except Exception as e: print("WARNING: could not read", name, e)
    return default
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "dist")
TODAY = datetime.date.today().isoformat()
PAGES = []  # (path, lastmod, priority) for the sitemap
esc = html.escape

# ---------------------------------------------------------------- icons
IC = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "wa": '<path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "check": '<path d="m5 12 5 5 9-10"/>',
 "pound": '<path d="M17 19H7c2-1.5 2.5-3.5 2.5-6V8a3.5 3.5 0 0 1 6.5-1.8"/><path d="M6 13h8"/>',
 "quote": '<path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7l5 5v11a2 2 0 0 1-2 2z"/><path d="M9 13h6M9 17h4"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "window": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
 "glass": '<rect x="3" y="4" width="7" height="16" rx="1"/><rect x="14" y="4" width="7" height="16" rx="1"/><path d="M5.5 8l2 -2M16.5 8l2-2"/>',
 "door": '<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17"/><path d="M3 21h18"/><circle cx="15" cy="12" r="1"/>',
 "bifold": '<path d="M3 4h18v17H3z"/><path d="m3 4 4.5 2v13L3 21M12 4v17M12 4l4.5 2v13L12 21"/>',
 "skylight": '<path d="M3 20 12 4l9 16z"/><path d="m9.5 13 5-1 1 3-5 1z"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.3-1.3a4 4 0 0 0-5-5L3 10l8-8 3 3z" transform="scale(.9) translate(1.3 1.3)"/>',
 "shop": '<path d="M3 9h18l-1.5-5h-15z"/><path d="M4 9v11h16V9"/><path d="M10 20v-6h4v6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.7-3.4 3.2-5 6-5s5.3 1.6 6 5"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14.5c2.6 0 4.4 1.5 5 4.5"/>',
 "award": '<circle cx="12" cy="9" r="5.5"/><path d="m9 13.5-1.5 7.5 4.5-2.5 4.5 2.5-1.5-7.5"/><path d="m10 9 1.4 1.4L14 7.8"/>',
 "leaf": '<path d="M20 4C9 4 4 9.5 4 16c0 1.3.2 2.6.6 4C8 12 13 9 17 8c-5 2.8-8.6 6.5-11 12 9.5 0 14-6 14-16z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7.5 14h1M11.5 14h1M15.5 14h1M7.5 17.5h1M11.5 17.5h1"/>',
 "edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
 "cube": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
 "send": '<path d="M21 3 3 10.5l7 3 3 7z"/><path d="m10 13.5 4.5-4.5"/>',
 "chevl": '<path d="m15 6-6 6 6 6"/>',
 "chevr": '<path d="m9 6 6 6-6 6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>',
 "zoom": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2M11 8v6M8 11h6"/>',
 "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
 "alert": '<path d="M12 3 2 21h20z"/><path d="M12 10v5M12 18v.5"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21 8 9l4-6 4 6z"/>',
 "dl": '<path d="M12 4v11M7 10l5 5 5-5"/><path d="M4 19h16"/>',
}
SOC = {
 "facebook": '<path d="M14 8h3V4h-3a5 5 0 0 0-5 5v3H6v4h3v8h4v-8h3l1-4h-4V9a1 1 0 0 1 1-1z"/>',
 "instagram": '<path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm5 5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 2a3 3 0 1 1 0 6 3 3 0 0 1 0-6zm5.5-3.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/>',
 "tiktok": '<path d="M16 2c.4 3 2.3 4.8 5 5v4c-1.9 0-3.5-.6-5-1.6V16a6 6 0 1 1-6-6v4a2 2 0 1 0 2 2V2z"/>',
}
def ic(name, cls=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{(" class=%s" % cls) if cls else ""}>{IC[name]}</svg>'

# ---------------------------------------------------------------- helpers
def fill(s, R):
    return s.replace("{R}", R).replace("{TEL}", PHONE_TEL).replace("{PHONE}", PHONE_DISPLAY)

def img(R, name, alt, cls="", eager=False, sizes=None):
    from PIL import Image
    p = os.path.join(SRC, "images", name + ".webp")
    if not os.path.exists(p): p = os.path.join(OUT, "images", name + ".webp")
    w, h = Image.open(p).size
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{R}images/{name}.webp" alt="{esc(alt)}" width="{w}" height="{h}" {load}{(" class=%s" % cls) if cls else ""}>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

BIZ_ID = DOMAIN + "/#business"
def business_schema():
    same = [u for u in SOCIAL.values() if u] + [p["url"] for p in REVIEW_PLATFORMS if p["url"] and p["key"] != "google"]
    o = {
      "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": BIZ_ID,
      "name": BRAND, "legalName": LEGAL_NAME, "url": DOMAIN + "/",
      "logo": DOMAIN + "/images/logo.png", "image": DOMAIN + "/images/og-image.jpg",
      "telephone": PHONE_TEL, "email": EMAIL,
      "address": {"@type": "PostalAddress", "streetAddress": ADDRESS["street"], "addressLocality": ADDRESS["town"],
                  "addressRegion": "London", "postalCode": ADDRESS["postcode"], "addressCountry": ADDRESS["country"]},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
         "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "09:00", "closes": "17:00"}],
      "areaServed": [{"@type": "City", "name": "London"}] + [{"@type": "Place", "name": r["name"]} for r in REGIONS],
      "identifier": {"@type": "PropertyValue", "propertyID": "Companies House number", "value": COMPANY_NO},
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Windows, doors and glazing services",
         "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{DOMAIN}/services/{s['slug']}/"}} for s in SERVICES]},
    }
    if same: o["sameAs"] = same
    return o

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + "/" + p} for i, (n, p) in enumerate(items)]}

def faq_schema(faqs, R=""):
    import re
    clean = lambda s: re.sub("<[^>]+>", "", fill(s, ""))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in faqs]}

def crumbs_html(R, items):
    li = "".join(f'<li><a href="{R}{p}">{esc(n)}</a></li>' for n, p in items[:-1]) + f'<li aria-current="page">{esc(items[-1][0])}</li>'
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{li}</ol></nav>'

# ---------------------------------------------------------------- page shell
NAV = [("3D Configurator", "design-your-window/"), ("Recent Work", "our-work/"), ("About Us", "about/"), ("Contact Us", "contact/")]
MOB_EXTRA = [("Reviews", "reviews/"), ("Areas we cover", "areas/"), ("Blog", "blog/")]

def header(R, path):
    cur = lambda p: ' aria-current="page"' if path == p else ""
    groups = {}
    for s_ in SERVICES: groups.setdefault(s_["group"], []).append(s_)
    dd = "".join(f'<div class="ddg"><span>{g}</span>' + "".join(f'<a href="{R}services/{x["slug"]}/">{esc(x["name"])}</a>' for x in items) + "</div>" for g, items in groups.items()) + f'<a class="ddall" href="{R}services/"><b>All services</b> {ic("arrow")}</a>'
    links = "".join(f'<a href="{R}{p}"{cur(p)}>{esc(n)}</a>' for n, p in NAV)
    mob_sub = "".join(f'<a href="{R}services/{s["slug"]}/">{esc(s["name"])}</a>' for s in SERVICES)
    mob = "".join(f'<a href="{R}{p}">{esc(n)}</a>' for n, p in [("Home", "")] + NAV + MOB_EXTRA)
    home_cur = ' aria-current="page"' if path == "" else ""
    svc_cur = ' class="on"' if path.startswith("services/") else ""
    quote_href = "#quote" if path == "" else f"{R}contact/"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
 <div class="wrap hbar">
  <a class="brand" href="{R or './'}" aria-label="{BRAND} — home"><img class="logo" src="{R}images/logo.webp" srcset="{R}images/logo.webp 640w, {R}images/logo-large.webp 1200w" sizes="240px" alt="{BRAND} logo" width="640" height="172"></a>
  <div class="hcta"><a class="hphone" href="tel:{PHONE_TEL}">{ic("phone")}<span>{PHONE_DISPLAY}<small>{HOURS_SHORT}</small></span></a><span class="hdiv"></span><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp Us</a></div>
  <div class="hright"><a class="icon-btn call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{ic("phone")}</a><a class="icon-btn wa" href="https://wa.me/{WHATSAPP}" aria-label="WhatsApp {BRAND}">{ic("wa")}</a><button class="icon-btn menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobnav">{ic("menu")}</button></div>
 </div>
</header>
<div class="mstrip"><a href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><span>{ic("clock")}{HOURS_SHORT}</span></div>
<nav class="navbar" aria-label="Main">
 <div class="wrap navin">
  <a href="{R or './'}" class="home"{home_cur}>{ic("home")}Home</a>
  <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true"{svc_cur}>Our Services {ic("chev")}</button><div class="dd-menu">{dd}</div></div>
  {links}
  <a class="navcta" href="{quote_href}">Get a Free Quote {ic("arrow")}</a>
 </div>
</nav>
<nav class="mobnav" id="mobnav" aria-label="Mobile">
 <a href="{R}services/">Our Services</a><div class="sub">{mob_sub}</div>{mob}
 <div class="btn-row"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div>
 <p style="margin-top:1.2rem;color:var(--mute);font-size:.9rem">{HOURS_SHORT} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</nav>'''

def footer(R):
    svc = "".join(f'<li><a href="{R}services/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in SERVICES)
    comp = "".join(f'<li><a href="{R}{p}">{n}</a></li>' for n, p in [("About us", "about/"), ("3D configurator", "design-your-window/"), ("Recent work", "our-work/"), ("Reviews", "reviews/"), ("Areas we cover", "areas/"), ("Blog", "blog/"), ("Get a free quote", "contact/")])
    legal = "".join(f'<a href="{R}{p}">{n}</a>' for n, p in [("Privacy policy", "privacy-policy/"), ("Cookie policy", "cookie-policy/"), ("Terms &amp; conditions", "terms/")]) + ('<a href="#" data-cookie-settings>Cookie settings</a>' if (GA_ID or GTM_ID or META_PIXEL_ID) else "")
    soc = "".join(f'<a href="{u}" rel="noopener" aria-label="{BRAND} on {k.title()}"><svg viewBox="0 0 24 24" aria-hidden="true">{SOC[k]}</svg></a>' for k, u in SOCIAL.items() if u)
    soc = f'<div class="social">{soc}</div>' if soc else ""
    fnav = "".join(f'<a href="{R}{p}">{n}</a>' for n, p in [("Home", ""), ("About Us", "about/"), ("Services", "services/"), ("Recent Work", "our-work/"), ("Reviews", "reviews/"), ("Contact", "contact/")])
    return f'''<footer class="site-foot">
 <div class="wrap">
  <div class="ftop"><a class="brand" href="{R or './'}" aria-label="{BRAND} — home"><img class="logo" src="{R}images/logo.webp" srcset="{R}images/logo.webp 640w, {R}images/logo-large.webp 1200w" sizes="260px" alt="{BRAND} logo" width="640" height="172" loading="lazy"></a>{soc}</div>
  <div class="fcontact">
   <a href="tel:{PHONE_TEL}">{ic("phone")}<span>Call us<b>{PHONE_DISPLAY}</b></span></a>
   <a href="https://wa.me/{WHATSAPP}">{ic("wa")}<span>WhatsApp<b>Chat with us</b></span></a>
   <a href="mailto:{EMAIL}">{ic("mail")}<span>Email<b>{EMAIL}</b></span></a>
  </div>
  <p class="fserve">{ic("pin")}Serving all of London · {ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]} · Open 7 days, 9am – 5pm</p>
  <div class="fcols">
   <div><h4>Our services</h4><ul class="two-col">{svc}</ul></div>
   <div><h4>Company</h4><ul>{comp}</ul></div>
   <div><h4>10-Year Frame Guarantee</h4><ul><li>Fully insured</li><li>Free, no-obligation quotes</li><li>Frames – 10 years</li><li>Glass – 5 years</li><li>Locking mechanisms – 2 years</li></ul></div>
  </div>
  <nav class="fnav" aria-label="Footer">{fnav}</nav>
  <div class="fbottom"><span>© {datetime.date.today().year} {LEGAL_NAME} ({SHORT_LEGAL}) · Registered in England &amp; Wales · Company no. {COMPANY_NO}</span><span class="flegal">{legal}</span></div>
 </div>
</footer>'''

def mbar(R):
    return f'''<div class="mbar" aria-label="Quick contact"><a class="c" href="tel:{PHONE_TEL}">{ic("phone")}Call Now</a><a class="w" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div>'''

def cookie(R):
    if not (GA_ID or GTM_ID or META_PIXEL_ID): return ""
    return f'''<div class="cookie" id="cookie" role="dialog" aria-modal="false" aria-labelledby="ck-t">
 <p id="ck-t"><b>Cookies</b> — we use cookies to see how our site is used and to measure our adverts. <a href="{R}cookie-policy/">Cookie policy</a></p>
 <div class="ck-prefs" hidden>
  <label><input type="checkbox" checked disabled> Necessary <small>always on</small></label>
  <label><input type="checkbox" data-ck="analytics"> Analytics <small>Google Analytics</small></label>
  <label><input type="checkbox" data-ck="marketing"> Marketing <small>Meta (Facebook &amp; Instagram)</small></label>
 </div>
 <div class="btn-row"><button class="btn btn-primary" data-c="all" type="button">Accept all</button><button class="btn btn-outline" data-c="none" type="button">Reject</button><button class="btn btn-link" data-c="manage" type="button">Manage</button><button class="btn btn-primary" data-c="save" type="button" hidden>Save choices</button></div>
</div>'''

def page(path, title, desc, body, schema=(), noindex=False, og=None, priority="0.7", body_class="", scripts=()):
    depth = path.count("/")
    R = "../" * depth
    canon = DOMAIN + "/" + path
    og_img = DOMAIN + "/images/" + (og + ".webp" if og else "og-image.jpg")
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    gsc = f'<meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY and path == "" else ""
    schemas = "".join(ld(s) for s in schema)
    doc = f'''<!DOCTYPE html>
<html lang="en-GB" data-ga="{GA_ID}" data-gtm="{GTM_ID}" data-pixel="{META_PIXEL_ID}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">{robots}{gsc}
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og_img}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#10294B">
<link rel="icon" href="{R}favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="{R}favicon.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{R}assets/site.css">
{schemas}
</head>
<body{(' class="%s"' % body_class) if body_class else ""}>
{header(R, path)}
<main id="main">
{fill(body, R)}
</main>
{footer(R)}
{mbar(R)}
<div class="lb" id="lb" role="dialog" aria-label="Photo viewer"><button class="x" type="button" aria-label="Close">✕</button><button class="pv" type="button" aria-label="Previous">←</button><img alt=""><button class="nx" type="button" aria-label="Next">→</button><p></p></div>
{cookie(R)}
<script src="{R}assets/site.js" defer></script>{"".join(f'<script src="{R}assets/{x}" defer></script>' for x in scripts)}
</body>
</html>'''
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    if not noindex: PAGES.append((path, priority))

# ---------------------------------------------------------------- shared blocks
def quote_form(R, title="Get your free quote", sub="Tell us about the job — photos help us price it faster."):
    if FORM_BACKEND == "netlify":
        FORM_ATTRS = f'action="{R}thank-you/" data-netlify="true" netlify-honeypot="_honey"'
        FORM_HIDDEN = ""
    else:
        FORM_ATTRS = f'action="{FORM_ACTION}"'
        FORM_HIDDEN = '<input type="hidden" name="_subject" value="New quote request — samdoubleglazingltd.co.uk"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_next" value="">'

    prods = [("uPVC Windows", "upvc-windows"), ("Aluminium Windows", "aluminium-windows"), ("French Doors", "french-doors"), ("Patio Doors", "patio-doors"),
             ("Bi-fold Doors", "bifold-doors"), ("Aluminium Sliding Doors", "aluminium-sliding-doors"), ("Front / back door", "new-windows-doors"),
             ("Conservatories", "conservatories"), ("Roof Lanterns", "roof-lanterns"), ("Other / not sure", "")]
    opts = "".join(f'<option value="{esc(n)}" data-slug="{sl}">{esc(n)}</option>' for n, sl in prods)
    needs = [("install", "Installation or replacement", "window"), ("glass", "Misted or broken glass", "glass"), ("repair", "Window or door repair", "wrench"), ("other", "Other / not sure", "chat")]
    nd = "".join(f'<input type="radio" id="{{FID}}n-{k}" name="need" value="{esc(t)}" data-need="{k}"><label for="{{FID}}n-{k}">{ic(icn)}<span>{esc(t)}</span></label>' for k, t, icn in needs)
    wa_fb = f"https://wa.me/{WHATSAPP}"
    return f'''<div class="form-card" id="quote-form">
<div class="fc-head">{ic("edit")}<h3>{title}</h3></div><p class="fc-sub">{sub}</p>
<div class="fail" role="alert" hidden><b>Your enquiry may not have been sent.</b><p>Your details are still filled in below — please try again, or send them to us on WhatsApp instead.</p><a class="btn btn-wa wa-fallback" href="{wa_fb}" rel="noopener">{ic("wa")}Send on WhatsApp instead</a></div>
<form class="qform" name="quote" {FORM_ATTRS} method="POST" enctype="multipart/form-data" data-next="{R}thank-you/" novalidate>
 <input type="hidden" name="form-name" value="quote">
 {FORM_HIDDEN}
 <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
 <input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign"><input type="hidden" name="utm_term"><input type="hidden" name="utm_content">
 <input type="hidden" name="click_id"><input type="hidden" name="referrer"><input type="hidden" name="landing_page"><input type="hidden" name="page">
 <fieldset class="fld full need"><legend>What do you need help with?</legend><div class="needs">{nd}</div><span class="msg">Please choose one</span></fieldset>
 <div class="fgrid">
  <div class="fld"><label for="f-name">Your name</label><span class="inp">{ic("user")}<input id="f-name" type="text" name="name" autocomplete="name" required></span><span class="msg">Please enter your name</span></div>
  <div class="fld"><label for="f-phone">Phone</label><span class="inp">{ic("phone")}<input id="f-phone" type="tel" name="phone" autocomplete="tel" inputmode="tel" required></span><span class="msg">Please enter a phone number we can call</span></div>
  <div class="fld full"><label for="f-pc">Postcode</label><span class="inp">{ic("pin")}<input id="f-pc" type="text" name="postcode" autocomplete="postal-code" autocapitalize="characters" required></span><span class="msg">Please enter your postcode, e.g. IG1 2ER</span></div>
  <div class="fld full"><label for="f-msg"><span class="dlabel">Short job description</span> <span class="opt">(optional)</span></label><textarea id="f-msg" name="description" rows="3" placeholder="e.g. Misted glass in the back bedroom window / back door has dropped and won't lock"></textarea></div>
  <div class="fld full"><span style="font-weight:700;font-size:.88rem">Photos <span class="opt">(optional)</span></span>
   <div class="drop" tabindex="0" role="button" aria-label="Add photos">{ic("upload")} Add photos — <b>take or choose</b><small class="cnt">Up to 6 photos</small></div>
   <input class="pick" type="file" accept="image/*" multiple hidden>
   <div class="thumbs"></div><div class="slots">{"".join(f'<input type="file" name="photo_{i}" accept="image/*" hidden>' for i in range(1, 7))}</div></div>
  <details class="fld full more"><summary>{ic("plus")}Add more details <span class="opt">(optional — sizes, colours, handles)</span></summary>
   <div class="fgrid more-in">
    <p class="fld full mm-note">No measurements? No problem — we measure everything at the free survey.</p>
    <div class="fld full"><label for="f-email">Email <span class="opt">(optional)</span></label><span class="inp">{ic("mail")}<input id="f-email" type="email" name="email" autocomplete="email"></span><span class="msg">Please check your email address</span></div>
    <div class="fld full"><label for="f-svc">Product</label><select id="f-svc" name="product"><option value="" selected>Please choose</option>{opts}</select></div>
    <div class="fld"><label for="f-w">Width (mm, approx.)</label><input id="f-w" type="text" name="width_mm" inputmode="numeric" placeholder="e.g. 1200"></div>
    <div class="fld"><label for="f-h">Height (mm, approx.)</label><input id="f-h" type="text" name="height_mm" inputmode="numeric" placeholder="e.g. 1050"></div>
    <div class="fld"><label for="f-col">Colour</label><select id="f-col" name="colour"><option value="">Not sure yet</option>{"".join(f'<option>{c}</option>' for c in ["White", "Anthracite Grey", "Black", "Golden Oak", "Rosewood", "Other"])}</select></div>
    <div class="fld"><label for="f-hdl">Handles</label><select id="f-hdl" name="handles"><option value="">Not sure yet</option>{"".join(f'<option>{c}</option>' for c in ["White", "Chrome", "Black", "Gold"])}</select></div>
    <div class="fld full"><label for="f-design">Other specifications</label><textarea id="f-design" name="design_details" rows="2" placeholder="Style, glass, opening — or use our 3D designer"></textarea></div>
   </div>
  </details>
  <div class="fld full"><label class="consent"><input type="checkbox" name="consent" value="Yes" required><span>I agree to {SHORT_LEGAL} using these details to reply to my enquiry, as explained in the <a href="{R}privacy-policy/">privacy policy</a>.</span></label><span class="msg">Please tick to let us reply to you</span></div>
 </div>
 <div class="fsubmit"><button class="btn btn-send" type="submit"><span>Send Enquiry</span>{ic("arrow")}</button><small>We reply during opening hours: {HOURS_TEXT}.</small></div>
</form>
</div>'''.replace("{FID}", "")

def promise_list():
    items = [("shield", "10-Year Frame Guarantee", "Frames – 10 years · Glass – 5 years · Locking mechanisms – 2 years"),
             ("check", "Fully insured", "on every job"),
             ("quote", "Free quotations", "no obligation, no pressure")]
    return '<ul class="promise">' + "".join(f'<li><span class="pi">{ic(i)}</span><div><b>{t}</b><span>{s}</span></div></li>' for i, t, s in items) + "</ul>"

def contact_details():
    return f'''<div class="cdetails">
 <div>{ic("home")}<span><b>{SHORT_LEGAL}</b> (registered as {LEGAL_NAME}, company no. {COMPANY_NO})</span></div>
 <div>{ic("phone")}<span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> — call or WhatsApp</span></div>
 <div>{ic("mail")}<span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
 <div>{ic("pin")}<span>{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</span></div>
 <div>{ic("clock")}<span>{HOURS_TEXT}</span></div>
</div>'''

def quote_section(R, heading="Get a free, no-obligation quote", sid="quote"):
    return f'''<section class="quote-sec" id="{sid}">
 <div class="wrap quote-grid">
  <div class="qinfo rv"><p class="kicker">Free quote</p><h2>{heading}</h2>
   <p class="lead">Send the details and a few photos — we'll come back with a free, no-obligation quote.</p>
   {promise_list()}
   <div class="btn-row"><a class="btn btn-light" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div>
  <div class="rv">{quote_form(R)}</div>
 </div>
</section>'''

def stars(n):
    return '<span class="stars" aria-hidden="true">' + "★" * int(round(n)) + "</span>" if n else ""

def platform_cards(R):
    out = []
    for p in REVIEW_PLATFORMS:
        if not (p["url"] or p["widget"]): continue
        score = ""
        if p["score"]:
            cnt = f'<small>{p["count"]} {p["unit"]}</small>' if p["count"] else ""
            score = f'<div class="plat-score"><b>{esc(p["score"])}</b>{stars(p["stars"])}{cnt}</div>'
            if p["stars"]: score += f'<span class="sr">Rated {esc(p["score"])} on {p["name"]}</span>'
        widget = f'<div class="widget">{p["widget"]}</div>' if p["widget"] else ""
        blurb = "" if (score or widget) else f'<p>Read what our customers say about us on {p["name"]}.</p>'
        link = f'<a class="link" href="{p["url"]}" rel="noopener">Read all reviews on {p["name"]} {ic("arrow")}</a>' if p["url"] else ""
        out.append(f'<div class="plat rv"><div class="plat-top"><span class="plat-logo" style="background:{p["color"]}">{p["letter"]}</span><span class="plat-name">{p["name"]} reviews</span></div>{score}{widget}{blurb}{link}</div>')
    return '<div class="rev-plat">' + "".join(out) + "</div>"

def featured_reviews(limit=None):
    revs = FEATURED_REVIEWS[:limit] if limit else FEATURED_REVIEWS
    if not revs: return ""
    cards = "".join(f'<figure class="quote-card rv">{stars(r.get("stars"))}<blockquote>“{esc(r["text"])}”</blockquote><footer><b>{esc(r["name"])}</b><span>via {esc(r["platform"])}</span></footer></figure>' for r in revs)
    return f'<div class="quotes">{cards}</div>'

def faq_html(faqs, R):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="ans"><p>{fill(a, R)}</p></div></details>' for q, a in faqs) + "</div>"

def svc_cards(R, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude: continue
        urgent = " urgent" if s.get("emergency") else ""
        out.append(f'<a class="svc-card rv{urgent}" href="{R}services/{s["slug"]}/"><span class="svc-ic">{ic(s["icon"])}</span><div><h3>{esc(s["name"])}</h3><p>{esc(s["tag"])}</p></div><span class="go">{ic("arrow")}</span></a>')
    return '<div class="svc-grid">' + "".join(out) + "</div>"

def work_grid(R, names, filters=False, rail=False):
    g = {n: (t, c, k, a) for n, t, c, k, a in GALLERY}
    figs = "".join(f'<figure class="work rv" data-cat="{g[n][2]}"><button type="button" aria-label="View larger: {esc(g[n][0])}">{img(R, n, g[n][3])}</button><figcaption><b>{esc(g[n][0])}</b><span>{esc(g[n][1])}</span></figcaption></figure>' for n in names)
    lb = ""
    fl = ""
    if filters:
        cats = [("all", "All")] + [(k, c) for k, c in dict((x[3], x[2]) for x in GALLERY).items()]
        fl = '<div class="filters">' + "".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{c}</button>' for k, c in cats) + "</div>"
    return fl + f'<div class="work-grid{" rail" if rail else ""}">{figs}</div>{lb}'

def trust_strip(R):
    g = REVIEW_PLATFORMS[0]
    gtxt = f'{esc(g["score"])}★ Google' if g["score"] else "Google<br>Reviews"
    items = [("shield", "Fully<br>Insured"), ("gem", "High Quality<br>Workmanship"), ("home", "All London<br>Coverage"), ("quote", "Free<br>Quotations"), ("star", "10-Year Frame<br>Guarantee")]
    lis = "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in items)
    return f'''<div class="trust"><div class="trust-in"><ul>{lis}</ul><a class="trust-call" href="tel:{PHONE_TEL}">{ic("phone")}<span>Call Now<b>{PHONE_DISPLAY}</b></span></a></div></div>'''

HOME_CARDS = [("Windows", "services/upvc-windows/", "card-upvc-windows", "White uPVC windows and back door"),
              ("Doors", "services/#doors", "card-new-windows-doors", "Anthracite grey French doors with side panel"),
              ("French Doors", "services/french-doors/", "card-french-doors", "White uPVC French door with side panel"),
              ("Patio Doors", "services/patio-doors/", "illus-patio-doors", "Illustration of a sliding patio door partly open"),
              ("Roof Lanterns", "services/roof-lanterns/", "card-roof-lanterns", "White roof lantern"),
              ("Bi-fold Doors", "services/bifold-doors/", "illus-bifold-doors", "Illustration of bi-fold doors partly folded")]
def service_tiles(R):
    return '<div class="tiles six">' + "".join(f'<a class="tile rv" href="{R}{u}"><span class="tile-im">{img(R, im, alt)}</span><span class="tile-lb">{esc(n)} {ic("arrow")}</span></a>' for n, u, im, alt in HOME_CARDS) + "</div>"

# ---------------- design tool
CFG_STYLES = [("casement", "Casement"), ("tilt-turn", "Tilt & Turn"), ("bay", "Bay Window"), ("sash", "Sash Window"), ("french", "French doors"), ("sliding", "Patio / sliding doors"), ("bifold", "Bi-fold doors")]
CFG_COLOURS = [("#f7f7f5", "White (RAL 9016)"), ("#383e42", "Anthracite Grey (RAL 7016)"), ("#090909", "Black (RAL 9005)"), ("wood:#b5762f", "Golden Oak (woodgrain finish)"), ("wood:#6b2f22", "Rosewood (woodgrain finish)")]
CFG_GLASS = [("clear", "Clear"), ("obscure", "Obscure")]
CFG_HANDLES = [("#f2f2f2", "White"), ("#c9ccd1", "Chrome"), ("#222", "Black"), ("#c9a24a", "Gold")]
def design_tool(R, full=False):
    st = "".join(f'<button type="button" data-k="style" data-v="{v}" aria-pressed="{str(i == 0).lower()}">{n}</button>' for i, (v, n) in enumerate(CFG_STYLES))
    co = "".join(f'<button type="button" class="sw" data-k="colour" data-v="{v}" data-n="{n}" aria-pressed="{str(i == 0).lower()}" aria-label="{n}" title="{n}" style="--c:{v.split(":")[-1]}"{" data-wood" if v.startswith("wood") else ""}></button>' for i, (v, n) in enumerate(CFG_COLOURS))
    gl = "".join(f'<button type="button" data-k="glass" data-v="{v}" aria-pressed="{str(i == 0).lower()}">{n}</button>' for i, (v, n) in enumerate(CFG_GLASS))
    CHROME = "Chrome"
    ha = "".join(f'<button type="button" class="sw sm" data-k="handle" data-v="{v}" data-n="{n}" aria-pressed="{str(n == CHROME).lower()}" aria-label="{n} handles" title="{n}" style="--c:{v}"></button>' for i, (v, n) in enumerate(CFG_HANDLES))
    return f'''<div class="cfg rv" id="design" data-quote="{R}contact/" data-wa="{WHATSAPP}">
 <div class="cfg-view">
  <span class="ext-badge">External view</span>
  <div class="stage" aria-hidden="true"><div class="turn"><svg class="cfg-svg" viewBox="0 0 320 360"></svg></div><div class="floor"></div></div>
  <div class="cfg-turn"><button type="button" class="spin" aria-label="Turn the design">⟲ 360°</button><span>Drag to turn</span></div>
 </div>
 <div class="cfg-ctl">
  <h2 class="cfg-title">Design Your Window &amp; Door</h2>
  <p class="cfg-sub">Shown from the outside (external view). Choose a style, colour, glass and handles — your design updates instantly. Then send it to us for a free quote.</p>
  <div class="cfg-step"><span class="n">1</span><div><b>Choose style</b><div class="opts">{st}</div></div></div>
  <div class="cfg-step"><span class="n">2</span><div><b>Select colour <em class="cn">White</em></b><div class="opts sws">{co}</div></div></div>
  <div class="cfg-step"><span class="n">3</span><div><b>Add glass &amp; handles</b><div class="opts">{gl}</div><div class="opts sws" style="margin-top:.6rem">{ha}<span class="hn">Chrome handles</span></div></div></div>
  <div class="cfg-go">
   <a class="btn btn-primary go-quote" href="{R}contact/">Get a quote for this design {ic("arrow")}</a>
   <a class="btn btn-wa go-wa" href="https://wa.me/{WHATSAPP}" rel="noopener">{ic("wa")}Send this design on WhatsApp</a>
   <button class="btn btn-outline go-dl" type="button">{ic("dl")}Download design image</button>
   <small>Final design confirmed at your free survey.</small>
  </div>
 </div>
</div>'''

def cta_band(R, svc=None):
    q = f"contact/?service={svc}" if svc else ("#quote" if not R else "contact/")
    return f'''<section><div class="wrap"><div class="cta-band rv"><div><h2>Ready for a free quote?</h2><p>Send photos on WhatsApp or use our quick form. {HOURS_SHORT}.</p></div>
<div class="btn-row"><a class="btn btn-light" href="{R}{q}">Get a free quote {ic("arrow")}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div></div></section>'''

def steps_html():
    s = [("Send photos", "Use the quote form or WhatsApp a few photos and rough sizes."), ("Free quote", "We send a clear price, and visit to measure where needed."),
         ("Made & fitted", "Made to measure and fitted by our own team, with the mess cleared away."), ("Guaranteed", "Frames – 10 years, Glass – 5 years, Locking mechanisms – 2 years.")]
    return '<ol class="steps">' + "".join(f'<li class="rv"><b>{a}</b><p>{b}</p></li>' for a, b in s) + "</ol>"

def london_map(R):
    cx, cy, rx, ry = 300, 230, 280, 205
    def pt(a, k=1): return cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a))
    zones = [("north-london", "North", -135, -45), ("east-london", "East", -45, 45), ("south-london", "South", 45, 135), ("west-london", "West", 135, 225)]
    out = []
    for slug, lab, a1, a2 in zones:
        x1, y1 = pt(a1); x2, y2 = pt(a2); lx, ly = pt((a1 + a2) / 2, .64)
        out.append(f'<a href="{R}areas/{slug}/" aria-label="{lab} London"><path class="zone" d="M{cx} {cy} L{x1:.1f} {y1:.1f} A{rx} {ry} 0 0 1 {x2:.1f} {y2:.1f} Z"/><text x="{lx:.0f}" y="{ly - (34 if lab == "West" else 0):.0f}" text-anchor="middle">{lab}</text></a>')
    river = "M8 214 C 90 200, 150 260, 225 240 S 330 205, 380 250 S 500 285, 592 236"
    bx, by = pt(-22, .72)
    return f'''<svg class="lmap" viewBox="0 0 600 460" role="img" aria-label="Map of London: we cover North, East, South, West and Central London">
{"".join(out)}<path class="river" d="{river}"/>
<a href="{R}areas/central-london/" aria-label="Central London"><circle class="zone" cx="{cx}" cy="{cy}" r="78"/><text x="{cx}" y="{cy + 5}" text-anchor="middle">Central</text></a>
<circle class="base" cx="{bx:.0f}" cy="{by:.0f}" r="7"/><text x="{bx - 12:.0f}" y="{by - 14:.0f}" text-anchor="middle" style="font-size:16px">Ilford (our base)</text>
</svg>'''

def region_pills(R):
    return '<div class="pills rv">' + "".join(f'<a href="{R}areas/{r["slug"]}/">{r["name"]} {ic("arrow")}</a>' for r in REGIONS) + "</div>"

def region_cards(R):
    return '<div class="region-list">' + "".join(f'<a class="region rv{" wide" if r["slug"] == "central-london" else ""}" href="{R}areas/{r["slug"]}/"><b>{r["name"]}</b><span>{", ".join(r["places"][:4])} and more</span></a>' for r in REGIONS) + "</div>"

# ================================================================ PAGES
HOME_SVC = [("uPVC Windows", "services/upvc-windows/", "card-upvc-windows", "White uPVC windows and back door fitted by Sam Double Glazing Ltd"),
            ("Aluminium Windows", "services/aluminium-windows/", "card-aluminium-windows", "Slim dark grey aluminium window frame"),
            ("French Doors", "services/french-doors/", "card-french-doors", "White uPVC French door with side panel"),
            ("Bi-fold Doors", "services/bifold-doors/", "illus-bifold-doors", "Illustration of bi-fold doors partly folded"),
            ("Sliding Patio Doors", "services/patio-doors/", "illus-patio-doors", "Illustration of a sliding patio door partly open"),
            ("Misted Glass Replacement", "services/misted-glass-replacement/", "card-misted-glass", "The same window misted before and clear after")]
BOROUGHS = ["Redbridge", "Newham", "Barking & Dagenham", "Waltham Forest", "Havering", "Hackney", "Tower Hamlets", "Croydon", "Lewisham", "Greenwich", "Ealing", "Barnet"]

def trust_row(R):
    items = [("award", "Quality<br>Workmanship"), ("shield", "Fully<br>Insured"), ("users", "Local London<br>Team"), ("cal", "Free<br>Quotation"), ("star", "10-Year Frame<br>Guarantee")]
    return '<div class="trow"><div class="wrap"><ul>' + "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in items) + "</ul></div></div>"

def cfg_art():
    """Small illustration for the configurator banner (laptop with a window design)."""
    sw = "".join(f'<rect x="{150 + i * 26}" y="176" width="20" height="14" rx="3" fill="{c}" stroke="#cfd6df"/>' for i, c in enumerate(["#ffffff", "#efe6cf", "#383e42", "#b5762f", "#6b2f22"]))
    return f'''<svg class="cfg-art" viewBox="0 0 330 250" aria-hidden="true">
 <rect x="30" y="20" width="270" height="180" rx="12" fill="#1b2a3d"/><rect x="40" y="30" width="250" height="160" rx="6" fill="#f4f6f8"/>
 <rect x="0" y="200" width="330" height="16" rx="8" fill="#c9d1db"/><rect x="130" y="200" width="70" height="6" rx="3" fill="#aab4c0"/>
 <rect x="56" y="44" width="80" height="140" rx="3" fill="#383e42"/><rect x="62" y="50" width="32" height="128" fill="#bcdcf0"/><rect x="98" y="50" width="32" height="128" fill="#bcdcf0"/>
 <path d="M66 54h12L66 90z" fill="#fff" opacity=".6"/><rect x="92" y="108" width="3" height="16" rx="1.5" fill="#c9ccd1"/>
 <rect x="150" y="46" width="124" height="10" rx="5" fill="#10294B"/><rect x="150" y="66" width="90" height="7" rx="3.5" fill="#cfd6df"/>
 <rect x="150" y="84" width="56" height="26" rx="6" fill="#fff" stroke="#D92732" stroke-width="2"/><rect x="212" y="84" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/>
 <rect x="150" y="118" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/><rect x="212" y="118" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/>
 <rect x="150" y="152" width="80" height="7" rx="3.5" fill="#cfd6df"/>{sw}
 <circle cx="292" cy="32" r="27" fill="#D92732" stroke="#fff" stroke-width="4"/><text x="292" y="40" text-anchor="middle" font-family="Poppins,sans-serif" font-weight="800" font-size="21" fill="#fff">3D</text>
</svg>'''

def review_carousel(R):
    if FEATURED_REVIEWS:
        cards = "".join(f'''<figure class="rc">{stars(r.get("stars") or 5)}<blockquote>“{esc(r["text"])}”</blockquote><figcaption>– {esc(r["name"])} <span>via {esc(r["platform"])}</span></figcaption></figure>''' for r in FEATURED_REVIEWS)
        return f'''<div class="carousel"><button class="cbtn prev" type="button" aria-label="Previous review">{ic("chevl")}</button><div class="ctrack">{cards}</div><button class="cbtn next" type="button" aria-label="Next review">{ic("chevr")}</button><div class="cdots"></div></div>'''
    return platform_cards(R)

def ba_items(service=None):
    out = []
    for it in load_json("before_after.json", {}).get("items") or []:
        b, a = image_stem(it.get("before", "")), image_stem(it.get("after", ""))
        if not (b and a): continue
        if not all(os.path.exists(os.path.join(SRC, "images", x + ".webp")) or os.path.exists(os.path.join(OUT, "images", x + ".webp")) for x in (b, a)):
            print("WARNING: before/after photo not found:", it.get("before"), it.get("after")); continue
        svcs = it.get("service") or []
        svcs = [svcs] if isinstance(svcs, str) else svcs
        if service and service not in svcs: continue
        from PIL import Image as _I
        _w, _h = _I.open(os.path.join(SRC, "images", b + ".webp")).size
        out.append({"ratio": f"{_w}/{_h}", "b": b, "a": a, "title": it.get("title") or "Before and after", "area": it.get("area", ""), "desc": it.get("description", "")})
    return out

def ba_cards(R, items):
    cards = ""
    for it in items:
        cap = esc(it["title"]) + (f' — {esc(it["area"])}' if it["area"] else "")
        cards += f'''<figure class="bacard rv"><div class="bapair">
 <button type="button" class="bai zoom" style="aspect-ratio:{it['ratio']}" aria-label="Enlarge before photo: {cap}">{img(R, it["b"], "Before: " + it["title"] + (", " + it["area"] if it["area"] else ""))}<em class="ba-lbl ba-b">Before</em><i class="zi">{ic("zoom")}</i></button>
 <button type="button" class="bai zoom" style="aspect-ratio:{it['ratio']}" aria-label="Enlarge after photo: {cap}">{img(R, it["a"], "After: " + it["title"] + (", " + it["area"] if it["area"] else ""))}<em class="ba-lbl ba-a">After</em><i class="zi">{ic("zoom")}</i></button>
</div><figcaption><b>{cap}</b>{("<span>" + esc(it["desc"]) + "</span>") if it["desc"] else ""}</figcaption></figure>'''
    return f'<div class="bagrid">{cards}</div>'

def before_after(R, service=None, heading="Before &amp; After", wrap=True, limit=None, more=False):
    items = ba_items(service)[:limit]
    if not items: return ""
    inner = f'''<div class="ctitle"><h2>{heading}</h2><p>Real jobs, photographed before and after. Tap a photo to enlarge it.</p></div>{ba_cards(R, items)}{f'<p class="center" style="margin-top:1.4rem"><a class="link" href="{R}our-work/">See more before &amp; after jobs {ic("arrow")}</a></p>' if more else ""}'''
    return f'<section class="ba-sec"><div class="wrap">{inner}</div></section>' if wrap else inner

OPTIONS = [("window", "New Windows &amp; Doors", "Installation and replacement of uPVC and aluminium windows, French, patio and bi-fold doors.", "services/new-windows-doors/"),
           ("glass", "Misted Glass Replacement", "Misted or broken double glazing replaced in your existing frame — no new window needed.", "services/misted-glass-replacement/"),
           ("wrench", "Window &amp; Door Repairs", "Faulty hinges, handles and locks, and dropped doors that won't close or lock.", "services/window-door-repairs/")]
REPAIR_WA = "https://wa.me/" + WHATSAPP + "?text=" + __import__("urllib.parse").parse.quote("Hi Sam, I’d like a repair quote. My postcode is ____. The problem is ____. I’ll attach a photo.")

def build_home():
    R = ""
    slides = HERO_SLIDES
    sl = "".join(f'<figure class="hs{" on" if i == 0 else ""}">{img(R, n, a, eager=(i == 0))}</figure>' for i, (n, a) in enumerate(slides))
    cur = ' aria-current="true"'
    dots = "".join(f'<button type="button" aria-label="Show photo {i + 1}"{cur if i == 0 else ""}></button>' for i in range(len(slides)))
    if len(slides) < 2: dots = ""
    video = ""
    if HERO_VIDEO:
        poster = f"{R}images/{slides[0][0]}.webp"
        video = f'<video class="hero2-video" muted autoplay loop playsinline preload="metadata" poster="{poster}" data-src="{R}{HERO_VIDEO}" aria-hidden="true"></video>'
    quote_wa = "https://wa.me/" + WHATSAPP + "?text=" + __import__("urllib.parse").parse.quote("Hi Sam, I’d like a free quote for windows or doors.")
    hero = f'''<section class="hero2 hero2--cinematic" aria-label="Sam Double Glazing Ltd — London windows and doors">
 <div class="hero2-slides" data-interval="2000" aria-hidden="true">{sl}</div>{video}
 <div class="hero2-shade"></div>
 <div class="wrap hero2-in">
  <div class="hero2-txt">
   <h1>London Windows &amp; Doors</h1>
   <p class="hero2-kicker">Installation &amp; Repairs</p>
   <a class="btn btn-wa btn-lg hero2-quote" href="{quote_wa}" target="_blank" rel="noopener">{ic("wa")}Get a Free Quote</a>
  </div>
  <div class="hero2-dots" role="group" aria-label="Photos">{dots}</div>
 </div>
</section>
<section class="hero-details"><div class="wrap hero-details-in">
 <p class="hero-details-copy">We supply and fit uPVC and aluminium windows and doors, replace misted glass and repair faulty hinges, handles and locks across London.</p>
 <div class="hero-details-actions">
  <a class="btn btn-wa btn-lg" href="{REPAIR_WA}" target="_blank" rel="noopener">{ic("wa")}Send a Repair Photo</a>
  <a class="hero-design-link" href="{R}design-your-window/">Design Your Own {ic("arrow")}</a>
  <a class="hero-form-link" href="#quote">{ic("edit")}Get a quote using our form</a>
 </div>
</div></section>'''
    options = f'''<section class="opts-sec" id="options"><div class="wrap"><div class="opt3">{"".join(f'<a class="ocard rv" href="{R}{u}"><span class="oic">{ic(i)}</span><span class="obody"><b>{t}</b><span>{d}</span></span><span class="ogo">{ic("arrow")}</span></a>' for i, t, d, u in OPTIONS)}</div></div></section>'''
    cards = "".join(f'''<a class="pcard rv" href="{R}{u}"><span class="pim">{img(R, im, alt)}</span><span class="plb"><b>{esc(n)}</b><i>{ic("arrow")}</i></span></a>''' for n, u, im, alt in HOME_SVC)
    services = f'''<section id="services" class="sec"><div class="wrap">
 <div class="ctitle"><h2>Our Services</h2><p>Professional installation, replacement and repairs for your home or business.</p></div>
 <div class="pgrid">{cards}</div>
 <div class="center"><a class="btn btn-outline-red" href="{R}services/">View All Services {ic("arrow")}</a></div>
</div></section>'''
    banner = f'''<section class="sec-tight"><div class="wrap"><div class="cfg-banner rv">
 <div><h2>Design Your Windows &amp; Doors</h2><p>Try our 3D configurator — choose the style, size, colour and glass and see it on screen before you get a quote.</p>
 <a class="btn btn-primary btn-lg" href="{R}design-your-window/">Try 3D Configurator {ic("arrow")}</a></div>{cfg_art()}
</div></div></section>'''
    why_items = [("award", "High-Quality Installations", "Durable, long-lasting and fitted by our own team."),
                 ("leaf", "Energy Efficiency", "Help reduce heat loss and save on energy bills."),
                 ("shield", "Security &amp; Peace of Mind", "Modern, reliable multi-point locking systems."),
                 ("wrench", "Repairs &amp; Replacements", "Keep your doors and windows in top condition."),
                 ("users", "Friendly, Local Service", "Honest advice and a no-pressure, free quote."),
                 ("check", "Fully Insured &amp; Guaranteed", "Frames – 10 years, Glass – 5 years, Locking mechanisms – 2 years.")]
    why = f'''<section class="sec tint"><div class="wrap">
 <div class="ctitle left"><h2>Why Choose Us?</h2><p>A trusted, local team for quality doors and windows across London.</p></div>
 <div class="wlist">{"".join(f'<div class="witem rv"><span class="wic">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in why_items)}</div>
</div></section>'''
    google = next((p for p in REVIEW_PLATFORMS if p["key"] == "google"), {})
    greviews = google.get("url", "")
    google_reviews = [r for r in FEATURED_REVIEWS if str(r.get("platform", "Google")).lower() == "google"][:3]
    if google_reviews:
        cards = "".join(
            f'<figure class="rc">{stars(r.get("stars") or 5)}<blockquote>“{esc(r["text"])}”</blockquote><figcaption>{esc(r["name"])}</figcaption><span class="review-source">Google review</span></figure>'
            for r in google_reviews
        )
        rating = ""
        if google.get("score") and google.get("count"):
            rating = f'<div class="google-rating"><b>{esc(str(google["score"]))}</b><span class="rating-stars">★★★★★</span><small>{esc(str(google["count"]))} Google reviews</small></div>'
        reviews = f'''<section class="sec home-reviews" id="reviews"><div class="wrap">
 <div class="ctitle"><p class="kicker">Customer feedback</p><h2>What customers say about us</h2></div>
 {rating}
 <div class="carousel home-google-carousel"><button class="cbtn prev" type="button" aria-label="Previous review">{ic("chevl")}</button><div class="ctrack">{cards}</div><button class="cbtn next" type="button" aria-label="Next review">{ic("chevr")}</button><div class="cdots"></div></div>
 <div class="center"><a class="link" href="{greviews}" target="_blank" rel="noopener">Read all reviews on Google {ic("arrow")}</a></div>
</div></section>'''
    else:
        # Do not fabricate reviews or rating figures: the project currently contains no verified Google review text.
        reviews = f'''<section class="sec home-reviews" id="reviews"><div class="wrap home-reviews-empty">
 <div><p class="kicker">Customer feedback</p><h2>Customer Reviews</h2><p>Read genuine feedback from customers on our Google Business Profile.</p></div>
 <a class="link" href="{greviews}" target="_blank" rel="noopener">Read all reviews on Google {ic("arrow")}</a>
</div></section>'''
    faqs = [("Do you offer free quotations?", "Yes — every quote is free and without obligation. Send us a few photos and rough sizes using the quote form or WhatsApp and we'll come back to you."),
            ("Can I replace just the glass unit?", "Often, yes. If the frame is in good condition we replace just the sealed glass unit — ideal for misted or broken double glazing. See <a href=\"{R}services/misted-glass-replacement/\">misted glass replacement</a>."),
            ("What areas in London do you cover?", "All of London — North, East, South, West and Central London, including every E, IG and RM postcode. See <a href=\"{R}areas/\">areas we cover</a>."),
            ("What guarantee do you provide?", "Our 10-Year Frame Guarantee: Frames – 10 years, Glass – 5 years, Locking mechanisms – 2 years. We're also fully insured."),
            ("How long does installation take?", "We'll confirm this with your quote. As a guide, a single window takes a few hours and a typical house is often done in one to two days. Glass replacements are usually done in one visit."),
            ("Do you supply and install, or just install?", "We do both — we measure, supply and install, and we also repair existing windows and doors.")]
    faq_quote = f'''<section class="sec tint" id="quote"><div class="wrap fq">
 <div class="fq-faq"><div class="ctitle left"><h2>Frequently Asked Questions</h2></div><div class="faq2">{"".join(f'<details class="rv"><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="ans"><p>{fill(a, R)}</p></div></details>' for q, a in faqs)}</div></div>
 <div>{quote_form(R, "Get a Free Quote", "Installation, glass or repair — tell us what you need and we'll get back to you with a free, no-obligation quote.")}</div>
</div></section>'''
    areas = f'''<section class="sec"><div class="wrap ac">
 <div class="area-card rv"><div class="amap"><span class="apin">{ic("pin")}<b>All of London<small>&amp; surrounding areas</small></b></span></div>
  <div class="abody"><h2>{ic("pin")}Areas We Cover</h2><p><b>All London boroughs</b>, from our base in Ilford — North, East, South, West and Central London.</p>
  <ul class="achecks">{"".join(f"<li>{ic('check')}{b}</li>" for b in BOROUGHS)}<li>{ic('check')}…and the rest of London</li></ul>
  <a class="link" href="{R}areas/">See all areas {ic("arrow")}</a></div></div>
 <div class="side-cards">
  <a class="consult rv" href="{R}contact/"><span class="cic">{ic("cal")}</span><span><b>Book Your Free Home Survey</b>At a time that works for you — 7 days, 9am – 5pm.</span>{ic("arrow")}</a>
  <div class="guar-mini rv"><h3>10-Year Frame Guarantee</h3><div><b>10</b><span>years<br>Frames</span></div><div><b>5</b><span>years<br>Glass</span></div><div><b>2</b><span>years<br>Locking mechanisms</span></div></div>
  <div class="cta-mini rv"><h3>Ready to upgrade your windows or doors?</h3><div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}">{ic("phone")}Call Now</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div>
 </div>
</div></section>'''
    tool = f'''<section class="dprev-sec" id="design"><div class="wrap"><a class="dprev rv" href="{R}design-your-window/">
 <span class="dprev-art">{cfg_art()}</span>
 <span class="dprev-txt"><b>Design your window or door in 3D</b><span>Choose the style, colour, glass and handles, see it from outside, then send the design with your quote — no need to type it all again.</span>
 <span class="btn btn-primary">{ic("window")}Design Your Window or Door</span></span></a></div></section>'''
    services = services.replace("<h2>Our Services</h2>", "<h2>All Our Services</h2>")
    body = hero + options + before_after(R, limit=2, more=True, heading="Our Recent Work") + tool + trust_row(R) + services + faq_quote + reviews + why + areas
    page("", f"Windows & Doors London | {BRAND}",
         f"Double glazing, uPVC and aluminium windows, French, patio and bi-fold doors across London. Misted glass replacement and repairs. Free quotes — {PHONE_DISPLAY}.",
         body, schema=[business_schema(), faq_schema([(q, a) for q, a in faqs])], priority="1.0")

CFG_RULES_DEFAULT = {"windows": {"min_panel": 450, "max_panel": 1000, "max_panels": 5},
                     "french": {"door_min": 1000, "door_max": 1600, "side_min": 300},
                     "bifold": {"min_panel": 600, "max_panel": 1000, "max_panels": 7},
                     "sliding": {"min_panel": 800, "max_panel": 1800, "max_panels": 4}}

def build_design():
    R = "../"
    cr = [("Home", ""), ("3D configurator", "design-your-window/")]
    rules = CFG_RULES_DEFAULT.copy(); rules.update(load_json("configurator.json", {}))
    steps = ["Product", "Style", "Size", "Colour", "Glass", "Layout", "Review", "Send"]
    stp = "".join(f'<li><button type="button" data-go="{i + 1}"><b>{i + 1}</b><span>{n}</span></button></li>' for i, n in enumerate(steps))
    sw = lambda k: "".join(f'<button type="button" class="sw" data-k="{k}" data-v="{v}" title="{n}" aria-label="{n}" style="--c:{v.split(":")[-1]}"{" data-wood" if v.startswith("wood") else ""}><i></i><span>{n}</span></button>' for v, n in CFG_COLOURS)
    body = f'''<section class="wz-hero"><div class="wrap"><h1>Window &amp; Door Configurator</h1><p>Design · Customise · Get a Free Quote</p></div></section>
<section class="wz-sec"><div class="wrap">
<div class="wz" id="wz" data-wa="{WHATSAPP}" data-rules=\'{json.dumps(rules)}\'>
 <ol class="wz-steps">{stp}</ol>
 <div class="wz-prog"><span>Step <b class="wz-n">1</b> of 8</span><div class="bar"><i></i></div><span class="pct">13% complete</span></div>
 <div class="wz-grid">
  <div class="wz-left">
   <div class="wz-view">
    <div class="wz-vtop"><span class="ext-badge">{ic("cube")}<em class="vlabel">External view</em></span><div class="vt" role="group" aria-label="View"><button type="button" data-view="out" aria-pressed="true">Outside</button><button type="button" data-view="in" aria-pressed="false">Inside</button></div></div>
    <div class="stage"><div class="turn"><div class="wz-svg"></div></div><div class="floor"></div></div>
    <div class="cfg-turn"><button type="button" class="spin">⟲ 360°</button><span>Drag to turn</span></div>
   </div>
   <div class="wz-sum"><h3>{ic("check")}Your configuration</h3><dl class="wz-dl"></dl></div>
  </div>
  <div class="wz-right">
   <div class="wz-pane" data-step="1"><h2>{ic("cube")}Choose your product</h2><p class="hint">Select the product you'd like to design. You can customise the style, size, colour and glass in the next steps.</p><div class="prods"></div></div>
   <div class="wz-pane" data-step="2"><h2>Style &amp; material</h2>
    <h3>Frame material</h3><div class="opts" data-group="material"><button type="button" data-k="material" data-v="uPVC">uPVC</button><button type="button" data-k="material" data-v="Aluminium">Aluminium</button></div>
    <div class="only-win"><h3>Opening style</h3><div class="opts"><button type="button" data-k="style" data-v="Casement">Casement</button><button type="button" data-k="style" data-v="Tilt &amp; Turn">Tilt &amp; Turn</button><button type="button" data-k="style" data-v="Bay Window">Bay Window</button><button type="button" data-k="style" data-v="Sash Window">Sash Window</button></div><figure class="sash-reference"><img src="{R}images/sash-window-reference.webp" alt="uPVC sash window with two vertically sliding sections, shown from outside and inside" loading="lazy"><figcaption>uPVC sash window — external and internal reference</figcaption></figure></div>
   </div>
   <div class="wz-pane" data-step="3"><h2>Size</h2><p class="hint">Enter the approximate size of the opening in millimetres.</p>
    <div class="dims"><label>Width (mm)<input type="number" inputmode="numeric" class="in-w" min="300" max="8000" step="10"></label><label>Height (mm)<input type="number" inputmode="numeric" class="in-h" min="300" max="3000" step="10"></label></div>
    <p class="dim-msg" hidden></p>
    <h3>Suggested layouts</h3><div class="sugs"></div><p class="note">Suggestion only – final design confirmed at your free survey.</p>
   </div>
   <div class="wz-pane" data-step="4"><h2>Colour</h2>
    <h3>Outside colour <em class="cn-out"></em></h3><div class="sws">{sw("out")}</div>
    <h3>Inside colour <em class="cn-in"></em></h3><div class="sws">{sw("in")}</div>
    <p class="note">Tap "Inside" above the picture to see the inside colour.</p>
   </div>
   <div class="wz-pane" data-step="5"><h2>Glass &amp; handles</h2>
    <h3>Glass</h3><div class="opts"><button type="button" data-k="glass" data-v="Clear">Clear</button><button type="button" data-k="glass" data-v="Obscure">Obscure (frosted)</button></div>
    <h3>Georgian bars</h3><div class="opts"><button type="button" data-k="bars" data-v="No">No bars</button><button type="button" data-k="bars" data-v="Yes">Georgian bars</button></div>
    <h3>Handle colour</h3><div class="opts">{"".join(f'<button type="button" class="hsw" data-k="handle" data-v="{n}" style="--c:{v}"><i></i>{n}</button>' for v, n in CFG_HANDLES)}</div>
   </div>
   <div class="wz-pane" data-step="6"><h2>Panel layout &amp; opening</h2>
    <div class="bifold-controls" hidden></div><div class="standard-layout-controls"><h3>Number of panels</h3><div class="opts pcount"></div>
    <h3 class="op-h">Opening or fixed <small>(tap a panel)</small></h3><div class="ptoggles"></div></div>
    <h3>Opening direction</h3><div class="opts"><button type="button" data-k="dir" data-v="Outward">Outward</button><button type="button" data-k="dir" data-v="Inward">Inward</button></div>
    <h3>Handle side <small>(main opening panel)</small></h3><div class="opts"><button type="button" data-k="hand" data-v="Left">Left</button><button type="button" data-k="hand" data-v="Right">Right</button></div>
   </div>
   <div class="wz-pane" data-step="7"><h2>Review your design</h2><p class="hint">Check your selections, then send them to us for a free quote.</p>
    <table class="spec"></table>
    <div class="wz-acts"><a class="btn btn-wa go-wa" href="https://wa.me/{WHATSAPP}" rel="noopener">{ic("wa")}Send this design on WhatsApp</a><button class="btn btn-outline go-dl" type="button">{ic("dl")}Download design image</button></div>
    <div class="nextbox">{ic("shield")}<div><b>What happens next?</b><p>We review your design, confirm the measurements at a free survey and send you a clear, no-obligation quote. No prices are shown online because everything is made to measure.</p></div></div>
   </div>
   <div class="wz-pane" data-step="8"><h2>Your details</h2><p class="hint">Your design is attached to this enquiry automatically.</p>{quote_form(R, "Get a quote for this design", "Add your details and any photos of the existing window or door.")}</div>
   <div class="wz-nav"><button type="button" class="btn btn-back">{ic("chevl")}Back</button><span class="wz-mid"></span><button type="button" class="btn btn-next">Next {ic("chevr")}</button></div>
  </div>
 </div>
</div>
</div></section>'''
    page("design-your-window/", f"3D Window & Door Configurator | Design Your Own | {BRAND}",
         "Design your uPVC or aluminium window, French, bi-fold or sliding door: choose the size, panel layout, colours, glass and handles, then get a free quote.",
         body, schema=[crumbs_schema(cr)], priority="0.7", scripts=("configurator.js",))

def build_services():
    R = "../"
    groups = {}
    for s_ in SERVICES: groups.setdefault(s_["group"], []).append(s_)
    secs = ""
    for g, items in groups.items():
        gid = g.lower().split()[0]
        secs += f'''<div class="slist rv" id="{gid}"><h2>{g}</h2>''' + "".join(f'<a href="{R}services/{x["slug"]}/"><span class="sli">{ic(x["icon"])}</span><span><b>{esc(x["name"])}</b><small>{esc(x["tag"])}</small></span>{ic("arrow")}</a>' for x in items) + "</div>"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Services", "services/")])}
 <h1>Our services</h1><p class="lead">uPVC and aluminium windows, doors, conservatories, roof lanterns, glass replacement and repairs — supplied, installed and repaired across London.</p></div></section>
<section><div class="wrap"><div class="slists">{secs}</div></div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>Four simple steps</h2></div></div>{steps_html()}</div></section>
{cta_band(R)}'''
    page("services/", f"Windows, Doors & Double Glazing Services London | {BRAND}",
         "uPVC and aluminium windows, French, patio, bi-fold and sliding doors, conservatories, roof lanterns, misted glass replacement and repairs across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Services", "services/")])], priority="0.9")
    for s in SERVICES:
        build_service(s)

def energy_block():
    return '''<div class="box energy" style="margin-top:2rem">
<h3>How much warmer will my home be?</h3>
<p style="color:var(--ink-2);margin-bottom:1.2rem">Heat escapes through glass. The bars show how fast — shorter is warmer.</p>
<div class="ebar"><span>Single glazing</span><div class="tr"><div class="fl" style="--w:100%">4.8</div></div></div>
<div class="ebar"><span>Older double glazing</span><div class="tr"><div class="fl" style="--w:58%">2.8</div></div></div>
<div class="ebar best"><span>New windows today</span><div class="tr"><div class="fl" style="--w:29%">1.4</div></div></div>
<p style="color:var(--ink-2);font-size:.93rem;margin-top:1rem">In plain English: a new window built to today's Building Regulations lets heat escape about <strong>three times more slowly</strong> than single glazing. The Energy Saving Trust estimates that replacing single glazing with A-rated double glazing in a typical semi-detached home in Great Britain saves around <strong>£85 a year</strong> on energy bills.</p>
<p style="font-size:.8rem;color:var(--mute);margin-top:.6rem">Figures are typical U-values in W/m²K (lower is better). Sources: <a href="https://energysavingtrust.org.uk/advice/windows-and-doors/" rel="noopener">Energy Saving Trust</a>; Approved Document L (England, 2021).</p>
</div>'''

def build_service(s):
    path = f"services/{s['slug']}/"
    R = "../../"
    cr = [("Home", ""), ("Services", "services/"), (s["short"], path)]
    faqs = [(q, a) for q, a in s["faqs"]]
    offer = "".join(f"<li>{fill(o, R)}</li>" for o in s["offer"])
    ben = "".join(f"<li>{b}</li>" for b in s["benefits"])
    ba = ""
    if s["slug"] == "misted-glass-replacement" and all(os.path.exists(os.path.join(SRC, "images", f"misted-{x}.webp")) for x in ("before", "after")):
        ba = f'''<h2>Misted glass — before and after</h2><div class="ba rv">{img(R, "misted-before", "Misted double glazed unit before repair")}<div class="after">{img(R, "misted-after", "Clear new sealed glass unit after repair")}</div><span class="tag" style="left:.8rem">Before</span><span class="tag" style="right:.8rem">After</span><span class="handle"></span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after"></div>'''
    emerg = ""
    if s.get("emergency"):
        emerg = f'''<div class="box navy rv" style="margin-top:2rem"><h3>{ic("alert")} Emergency glass replacement</h3><p>Broken window or door glass? We're available <strong style="color:#fff">7 days a week, 9am – 5pm</strong>. Call now and we'll make it safe and secure, and arrange the replacement glass.</p><a class="btn btn-light" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>'''
    side = f'''<aside class="side">
 <div class="box navy"><h3>Free, no-obligation quote</h3><p>Send photos and rough sizes and we'll get back to you.</p><a class="btn btn-light" href="{R}contact/?service={s['slug']}">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>10-Year Frame Guarantee</h3><ul class="ticks prose" style="margin:0"><li>Frames – 10 years</li><li>Glass – 5 years</li><li>Locking mechanisms – 2 years</li><li>Fully insured</li><li>Free, no-obligation quotes</li></ul></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><a class="link" href="tel:{PHONE_TEL}" style="margin-top:.6rem">{ic("phone")}{PHONE_DISPLAY}</a></div>
</aside>'''
    body = f'''<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>{esc(s["name"])}</h1><p class="lead">{s["intro"]}</p>
  <div class="btn-row"><a class="btn btn-primary" href="{R}contact/?service={s['slug']}">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div>
 <div class="phero-img">{img(R, s["img"], s["alt"], eager=True)}</div>
</div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>What we offer</h2><ul class="ticks">{offer}</ul>
  <h2>Why it's worth it</h2><ul class="ticks">{ben}</ul>
  {energy_block() if s.get("energy") else ""}{before_after(R, s["slug"], "Before &amp; After", wrap=False)}{emerg}
  <h2>Questions</h2>{faq_html(faqs, R)}
 </div>
 {side}
</div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>From photo to fitted</h2></div></div>{steps_html()}</div></section>
<section><div class="wrap"><p class="kicker">More services</p><div class="pills">{"".join(f'<a href="{R}services/{o["slug"]}/">{esc(o["name"])} {ic("arrow")}</a>' for o in SERVICES if o is not s)}</div></div></section>
{cta_band(R, s["slug"])}'''
    schema = [crumbs_schema(cr), faq_schema(faqs),
              {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
               "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}]
    page(path, s["title"], s["desc"], body, schema=schema, og=s["img"], priority="0.9")

def build_areas():
    R = "../"
    chips = ""
    for r in REGIONS:
        chips += f'<h3 style="margin:1.6rem 0 .7rem"><a href="{R}areas/{r["slug"]}/" class="link">{r["name"]} {ic("arrow")}</a></h3><div class="chips">' + "".join(f'<a href="{R}areas/{r["slug"]}/">{p}</a>' for p in r["postcodes"]) + "</div>"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Areas we cover", "areas/")])}
 <h1>Areas we cover</h1><p class="lead">We supply, fit and repair windows and doors across <strong>all of London</strong> — North, East, South, West and Central — from our base in Ilford.</p></div></section>
<section><div class="wrap areas-grid"><div>{region_cards(R)}</div><div>{london_map(R)}</div></div></section>
<section class="tint"><div class="wrap"><p class="kicker">Postcodes</p><h2>Find your postcode</h2><p class="lead" style="margin-top:.8rem">Not listed? We very likely still cover you — just <a href="{R}contact/">ask</a>.</p>{chips}</div></section>
{cta_band(R)}'''
    page("areas/", f"Areas We Cover — All of London | {BRAND}",
         "Windows, doors and glazing across all of London: North, East, South, West and Central London, including E, IG and RM postcodes. Based in Ilford.",
         body, schema=[crumbs_schema([("Home", ""), ("Areas we cover", "areas/")])], priority="0.8")
    for r in REGIONS:
        path = f"areas/{r['slug']}/"; R2 = "../../"
        cr = [("Home", ""), ("Areas", "areas/"), (r["name"], path)]
        pcs = "".join(f'<a href="{R2}contact/?postcode={p}">{p}</a>' for p in r["postcodes"])
        svc = "".join(f'<li><a href="{R2}services/{s["slug"]}/">{esc(s["name"])}</a> in {r["name"]}</li>' for s in SERVICES)
        others = " · ".join(f'<a href="{R2}areas/{o["slug"]}/">{o["name"]}</a>' for o in REGIONS if o is not r)
        body = f'''<section class="phero"><div class="wrap">{crumbs_html(R2, cr)}
 <h1>Windows, doors &amp; double glazing in {r["name"]}</h1><p class="lead">{r["intro"]}</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R2}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Our services in {r["name"]}</h2><ul class="ticks">{svc}</ul>
  <h2>Places we cover</h2><p>{", ".join(r["places"])} — and everywhere in between.</p>
  <h2>Postcodes</h2><p>Tap your postcode to start a quote.</p><div class="chips">{pcs}</div>
  <h2>Other areas</h2><p>{others}</p>
 </div>
 <aside class="side"><div class="box navy"><h3>Free quote in {r["name"]}</h3><p>Send photos and rough sizes — we'll reply during opening hours.</p><a class="btn btn-light" href="{R2}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><p style="color:var(--ink-2);margin-top:.6rem">Glass replacement and repairs 7 days a week, 9am – 5pm.</p></div></aside>
</div></section>
{cta_band(R2)}'''
        page(path, f"Double Glazing, Windows & Doors {r['name']} | {BRAND}",
             f"uPVC and aluminium windows, doors, double glazing, glass replacement and repairs in {r['name']} — {', '.join(r['places'][:4])}. Free quotes: {PHONE_DISPLAY}.",
             body, schema=[crumbs_schema(cr), {"@context": "https://schema.org", "@type": "Service", "name": f"Windows and doors in {r['name']}", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": r["name"]}}], priority="0.8")

def build_work():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Recent work", "our-work/")])}
 <h1>Recent work</h1><p class="lead">A selection of windows, doors and roof glazing we have installed. Tap a photo to see it larger.</p></div></section>
{before_after(R, None, "Before &amp; After")}
<section><div class="wrap">{"<h2 style='margin-bottom:1.2rem'>More of our work</h2>" if ba_items() else ""}{work_grid(R, [g[0] for g in GALLERY], filters=True)}</div></section>
{cta_band(R)}'''
    page("our-work/", f"Recent Work — Windows & Doors Gallery London | {BRAND}",
         "Photos of uPVC and aluminium windows, French doors, bi-folds and roof glazing installed by Sam Double Glazing Ltd across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Recent work", "our-work/")])])

def build_reviews():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Reviews", "reviews/")])}
 <h1>Customer reviews</h1><p class="lead">See what customers across London say about {BRAND} on Google, MyBuilder and MyJobQuote.</p></div></section>
<section><div class="wrap">{platform_cards(R)}{featured_reviews()}</div></section>
<section class="tint"><div class="wrap narrow" style="text-align:center"><h2>Had work done by us?</h2><p class="lead" style="margin:1rem auto 1.5rem">We'd really appreciate a review — it helps other Londoners find a trader they can trust.</p>
<a class="btn btn-primary" href="{REVIEW_PLATFORMS[0]["url"]}" rel="noopener">Leave a Google review {ic("arrow")}</a></div></section>
{cta_band(R)}'''
    page("reviews/", f"Reviews — Google, MyBuilder & MyJobQuote | {BRAND}",
         "Read customer reviews of Sam Double Glazing Ltd on Google, MyBuilder and MyJobQuote. Windows, doors and glazing across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Reviews", "reviews/")])])

def build_about():
    R = "../"
    team = ""
    if os.path.exists(os.path.join(SRC, "images", "team.webp")):
        team = f'<div class="phero-img">{img(R, "team", "The " + BRAND + " team with their van")}</div>'
    body = f'''<section class="phero"><div class="wrap{" phero-grid" if team else ""}"><div>{crumbs_html(R, [("Home", ""), ("About us", "about/")])}
 <h1>About {BRAND}</h1><p class="lead">A London windows and doors company based in Ilford, supplying, installing and repairing uPVC and aluminium windows and doors across the capital.</p></div>{team}</div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Who we are</h2>
  <p>{BRAND} is based on {ADDRESS["street"]} in {ADDRESS["town"]} and works right across London — North, East, South, West and Central — on everything from a single misted glass unit to new windows, French doors, bi-folds, conservatories and roof lanterns.</p>
  <p>You deal with the same people from start to finish: we measure, supply and fit your windows and doors with our own team, and look after you afterwards.</p>
  <h2>How we work</h2>
  <ul class="ticks"><li>Free, no-obligation quotes — send photos for a fast quote</li><li>Everything measured and made to order</li><li>Tidy installation, with the old windows and doors taken away</li><li>Repairs where a repair makes more sense than a replacement</li><li>Open 7 days, 9am – 5pm</li></ul>
  <h2>Our guarantees</h2>
  <ul class="ticks"><li><strong>Frames</strong> – 10 years</li><li><strong>Glass</strong> – 5 years</li><li><strong>Locking mechanisms</strong> – 2 years</li><li>Fully insured</li></ul>
 </div>
 <aside class="side"><div class="box navy"><h3>Talk to us</h3><p>Call or WhatsApp {PHONE_DISPLAY} — open 7 days, 9am – 5pm.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp us</a></div></aside>
</div></section>
{cta_band(R)}'''
    page("about/", f"About Us | {BRAND} — Windows & Doors London",
         f"{BRAND} supplies, installs and repairs uPVC and aluminium windows and doors across London from Ilford. Fully insured, open 7 days.",
         body, schema=[crumbs_schema([("Home", ""), ("About us", "about/")]), business_schema()])

def build_contact():
    R = "../"
    q = "+".join(f'{ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]}'.split())
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Get a quote", "contact/")])}
 <h1>Get a free quote</h1><p class="lead">Fill in the form with a few photos, or call or WhatsApp <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. {HOURS_SHORT}.</p></div></section>
{quote_section(R, "Tell us about your job", sid="quote").replace('<p class="kicker">Free quote</p>', "")}
<section><div class="wrap areas-grid" style="align-items:start">
 <div><p class="kicker">Find us</p><h2>Contact details</h2>
  <table class="hours" style="margin-top:1.4rem"><tr><td>Phone / WhatsApp</td><td><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></td></tr><tr><td>Email</td><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr><tr><td>Address</td><td>{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</td></tr></table>
  <h3 style="margin:2rem 0 .6rem">Opening hours</h3>
  <table class="hours">{"".join(f"<tr><td>{d}</td><td>9am – 5pm</td></tr>" for d in ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])}</table>
</div>
 <div class="map-embed"><iframe src="https://www.google.com/maps?q={q}&output=embed" title="Map showing {ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>
<section class="tint"><div class="wrap two"><div><p class="kicker">FAQ</p><h2>Common questions</h2></div>{faq_html(HOME_FAQS, R)}</div></section>'''
    page("contact/", f"Get a Free Quote & Contact | {BRAND} London",
         f"Free quotes for windows, doors, double glazing and repairs across London. Call or WhatsApp {PHONE_DISPLAY}, email {EMAIL}. Open 7 days, 9am–5pm.",
         body, schema=[crumbs_schema([("Home", ""), ("Get a quote", "contact/")]), business_schema(), faq_schema(HOME_FAQS)], priority="0.9")

def build_thanks():
    R = "../"
    body = f'''<section><div class="wrap narrow" style="text-align:center;padding-block:2rem">
 <div style="width:4.5rem;height:4.5rem;border-radius:50%;background:var(--ok);color:#fff;display:grid;place-items:center;margin:0 auto 1.5rem">{ic("check").replace('stroke-width="1.9"', 'stroke-width="3" width="34" height="34"')}</div>
 <h1 style="font-size:clamp(2rem,4vw,3rem)">Thank you — we've got your enquiry</h1>
 <p class="lead" style="margin:1.2rem auto">We'll look at your details and photos and get back to you with a quote. We reply during opening hours: {HOURS_TEXT}.</p>
 <p class="lead" style="margin:0 auto 2rem">If it's urgent — for example broken glass — please call us on <a href="tel:{PHONE_TEL}"><strong>{PHONE_DISPLAY}</strong></a>.</p>
 <div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{R}">Back to the homepage</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp us</a></div>
</div></section>'''
    page("thank-you/", f"Thank you | {BRAND}", "Thanks for your enquiry.", body, noindex=True, body_class="thanks")

def build_privacy():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Privacy policy", "privacy-policy/")])}<h1>Privacy policy</h1><p class="lead">How {LEGAL_NAME} collects and uses your personal information. Last updated: {datetime.date.today().strftime("%-d %B %Y")}.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>Who we are</h2>
<p>{LEGAL_NAME} ("{SHORT_LEGAL}", "we", "us"), company number {COMPANY_NO}, {ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}, is the data controller for personal information collected through this website. Contact us about anything in this policy at <a href="mailto:{EMAIL}">{EMAIL}</a> or {PHONE_DISPLAY}.</p>
<h2>What we collect</h2>
<p>When you use our quote form we collect your name, phone number, postcode, email address (if you give it), the service you're interested in, your message and any photos you upload. If you call, WhatsApp or email us, we receive the details you send.</p>
<h2>How we use it</h2>
<ul><li>To reply to your enquiry and prepare a quote</li><li>To arrange surveys, fitting and repairs, and to provide aftercare and guarantees</li><li>To keep records we need for accounting, tax and legal purposes</li></ul>
<p>We do not sell your information or use it for marketing without your permission.</p>
<h2>Our legal basis</h2>
<p>We use your information to take steps at your request before entering into a contract (giving you a quote) and to perform that contract. We rely on your consent, given on the quote form, to reply to your enquiry, and on legitimate interests for keeping business records. Where the law requires us to keep records (for example for tax), we rely on legal obligation.</p>
<h2>Who we share it with</h2>
<ul>
<li><strong>Netlify</strong> — hosts this website and securely stores quote-form enquiries and photos so we can reply to you.</li>
<li><strong>Google</strong> — the contact page shows an embedded Google Map, which Google may use to set cookies when it loads.</li>
<li><strong>Website hosting</strong> — our website host processes basic technical data (such as IP addresses) to deliver the site.</li>
<li>Suppliers and manufacturers only where needed to make or fit your windows or doors (for example, delivery address).</li>
</ul>
<p>Some of these providers may process data outside the UK; where they do, they use legal safeguards such as standard contractual clauses.</p>
<h2>How long we keep it</h2>
<p>Enquiries that don't go ahead are deleted within 12 months. If you become a customer, we keep job records for the length of the guarantee plus 6 years, so we can honour the guarantee and meet legal requirements.</p>
<h2 id="cookies">Cookies</h2>
<p>We only use analytics or marketing cookies if you allow them. See our <a href="{R}cookie-policy/">cookie policy</a> for details and how to change your choice. The embedded Google Map on the contact page may set Google cookies.</p>
<h2>Your rights</h2>
<p>You have the right to ask for a copy of your information, to have it corrected or deleted, to object to or restrict how we use it, and to withdraw consent at any time. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll respond within one month.</p>
<p>If you're unhappy with how we've handled your information, you can complain to the Information Commissioner's Office (ICO) at <a href="https://ico.org.uk/make-a-complaint/" rel="noopener">ico.org.uk</a> or on 0303 123 1113.</p>
</div></div></section>'''
    page("privacy-policy/", f"Privacy Policy | {BRAND}", f"How {LEGAL_NAME} collects, uses and protects your personal information under UK GDPR.", body,
         schema=[crumbs_schema([("Home", ""), ("Privacy policy", "privacy-policy/")])], priority="0.3")

def build_cookies():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Cookie policy", "cookie-policy/")])}<h1>Cookie policy</h1><p class="lead">How this website uses cookies and how you can control them.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>What cookies are</h2><p>Cookies are small files saved on your device when you visit a website. Some are needed for the site to work; others help us understand how the site is used or measure our advertising.</p>
<h2>Cookies we use</h2>
<ul>
<li><strong>Strictly necessary</strong> — remember your cookie choice. These are always on.</li>
<li><strong>Analytics</strong> (Google Analytics 4, via Google Tag Manager) — show us which pages are visited and how people find the site. Only set if you accept analytics cookies.</li>
<li><strong>Marketing</strong> (Meta Pixel) — measure visits from our Facebook and Instagram adverts. Only set if you accept marketing cookies.</li>
<li><strong>Google Maps</strong> — the map on our contact page is provided by Google, which may set its own cookies when the map loads.</li>
</ul>
<h2>Your choices</h2><p>When you first visit, you can accept all cookies, reject non-essential cookies, or choose which types to allow. You can change your mind at any time by clearing this site's cookies in your browser settings, which shows the choice again.</p>
<h2>More information</h2><p>See our <a href="{R}privacy-policy/">privacy policy</a> for how we handle personal information, or contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></div></section>'''
    page("cookie-policy/", f"Cookie Policy | {BRAND}", f"How the {BRAND} website uses cookies, and how to accept, reject or manage them.", body,
         schema=[crumbs_schema([("Home", ""), ("Cookie policy", "cookie-policy/")])], priority="0.2")

def build_terms():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Terms & conditions", "terms/")])}<h1>Terms &amp; conditions</h1><p class="lead">The terms that apply to quotes and work carried out by {LEGAL_NAME}.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>About us</h2><p>{LEGAL_NAME} ("{SHORT_LEGAL}") is registered in England and Wales, company number {COMPANY_NO}, {ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}.</p>
<h2>Quotes</h2><p>Quotes are free and without obligation. A quote is based on the information and measurements available at the time and is confirmed after a survey. Designs created with our online configurator are a guide only; the final design is confirmed at your free survey.</p>
<h2>Orders and payment</h2><p>An order is confirmed when you accept our written quote and pay the deposit stated on it. The balance is due on completion of the work. Products are made to measure for your property.</p>
<h2>Cancellation</h2><p>If you entered the contract at your home or away from our premises, you may have a legal right to cancel within 14 days. Because products are made to measure, if you cancel after manufacture has started at your request we may charge for costs already incurred, as allowed by law.</p>
<h2>Installation</h2><p>We'll agree a date for installation. Please make sure we have clear access to the work areas. We'll remove the old windows or doors and leave the site tidy.</p>
<h2>Guarantees</h2><ul><li>Frames – 10 years</li><li>Glass – 5 years</li><li>Locking mechanisms (locks, handles and hinges) – 2 years</li></ul>
<p>Guarantees cover faults in materials and workmanship and don't cover accidental damage, misuse or normal wear. They are in addition to your statutory rights.</p>
<h2>Website</h2><p>We aim to keep the information on this website accurate but it may change without notice. Photos show examples of our work.</p>
<h2>Contact</h2><p>Questions about these terms? Contact <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE_DISPLAY}.</p>
</div></div></section>'''
    page("terms/", f"Terms & Conditions | {BRAND}", f"Terms and conditions for quotes, orders, installation and guarantees from {LEGAL_NAME}.", body,
         schema=[crumbs_schema([("Home", ""), ("Terms & conditions", "terms/")])], priority="0.2")

def build_blog():
    R = "../"
    cards = "".join(f'<a class="post-card rv" href="{R}blog/{p["slug"]}/"><div class="im">{img(R, p["img"], p["alt"])}</div><div class="bd"><small>{p["cat"]} · {p["mins"]} min read</small><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="link">Read article {ic("arrow")}</span></div></a>' for p in POSTS)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Blog", "blog/")])}<h1>Advice &amp; guides</h1><p class="lead">Plain-English advice on windows, doors, glass and repairs from the {BRAND} team.</p></div></section>
<section><div class="wrap"><div class="posts">{cards}</div></div></section>{cta_band(R)}'''
    page("blog/", f"Blog — Windows, Doors & Glazing Advice | {BRAND}", "Practical advice on misted double glazing, choosing bifold, sliding or French doors, and adding roof windows to your loft.",
         body, schema=[crumbs_schema([("Home", ""), ("Blog", "blog/")])])
    for p in POSTS:
        path = f"blog/{p['slug']}/"; R2 = "../../"
        cr = [("Home", ""), ("Blog", "blog/"), (p["title"], path)]
        more = "".join(f'<a class="post-card rv" href="{R2}blog/{o["slug"]}/"><div class="bd"><small>{o["cat"]}</small><h3>{esc(o["title"])}</h3><span class="link">Read {ic("arrow")}</span></div></a>' for o in POSTS if o is not p)
        body = f'''<section class="phero"><div class="wrap phero-grid"><div>{crumbs_html(R2, cr)}<h1>{esc(p["h1"])}</h1><p class="lead">{esc(p["desc"])}</p>
 <div class="article-meta"><span>{p["cat"]}</span><span>{p["mins"]} min read</span><span>By {BRAND}</span></div></div><div class="phero-img">{img(R2, p["img"], p["alt"], eager=True)}</div></div></section>
<section><div class="wrap two"><article class="prose">{fill(p["body"], R2)}
 <p><a class="btn btn-primary" href="{R2}contact/" style="margin-top:1rem;color:#fff">Get a free quote {ic("arrow")}</a></p></article>
 <aside class="side"><div class="box navy"><h3>Need a hand?</h3><p>Send photos on WhatsApp or call {PHONE_DISPLAY}. {HOURS_SHORT}.</p><a class="btn btn-light" href="{R2}contact/">Get a free quote</a></div>
 <div style="display:grid;gap:1rem">{more}</div></aside></div></section>'''
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["h1"], "description": p["desc"], "image": f'{DOMAIN}/images/{p["img"]}.webp',
               "datePublished": TODAY, "dateModified": TODAY, "author": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"},
               "publisher": {"@id": BIZ_ID}, "mainEntityOfPage": DOMAIN + "/" + path}
        page(path, f'{p["title"]} | {BRAND}', p["desc"], body, schema=[crumbs_schema(cr), art], og=p["img"], priority="0.6")

def build_404():
    body = f'''<section><div class="wrap narrow" style="text-align:center;padding-block:3rem"><h1>Page not found</h1><p class="lead" style="margin:1rem auto 2rem">Sorry, that page doesn't exist. Try one of these instead:</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="/">Homepage</a><a class="btn btn-outline" href="/services/">Our services</a><a class="btn btn-outline" href="/contact/">Get a quote</a></div></div></section>'''
    # 404 is served from any URL depth, so it uses root-relative links
    page("404-tmp/", f"Page not found | {BRAND}", "Page not found.", body, noindex=True)
    s = open(os.path.join(OUT, "404-tmp", "index.html")).read().replace('href="../', 'href="/').replace('src="../', 'src="/')
    open(os.path.join(OUT, "404.html"), "w").write(s); shutil.rmtree(os.path.join(OUT, "404-tmp"))

def build_redirects():
    for old, new in REDIRECTS.items():
        target = DOMAIN + "/" + new
        p = os.path.join(OUT, old) if old.endswith(".html") else os.path.join(OUT, old.strip("/"), "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{target}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}"></head><body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>')

def build_seo_files():
    sm = "".join(f"<url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\nDisallow: /admin/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN.split("//")[1] + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

# ---------------------------------------------------------------- admin data (edited in /admin)
import re as _re
def slugify(t): return _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def process_uploads():
    """Photos uploaded in the admin panel: resize to max 1600px and save as WebP under 200 KB."""
    from PIL import Image, ImageOps
    src = os.path.join(SRC, "images", "uploads"); out = os.path.join(OUT, "images", "uploads")
    if not os.path.isdir(src): return
    for f in os.listdir(src):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp"): continue
        try:
            im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
        except Exception as e:
            print("WARNING: skipped photo", f, e); continue
        if max(im.size) > 1600: im.thumbnail((1600, 1600), Image.LANCZOS)
        q = 80
        dst = os.path.join(out, slugify(stem) + ".webp")
        while True:
            im.save(dst, "WEBP", quality=q, method=6)
            if os.path.getsize(dst) < 195_000 or q <= 40: break
            q -= 8
        if ext.lower() != ".webp" or slugify(stem) != stem:
            try: os.remove(os.path.join(out, f))
            except FileNotFoundError: pass

def image_stem(path):
    stem = os.path.splitext(path.split("/images/", 1)[-1])[0]
    if stem.startswith("uploads/"): stem = "uploads/" + slugify(stem[8:])
    return stem

HERO_SLIDES = [("hero-french-doors", "Anthracite grey French doors fitted by Sam Double Glazing Ltd")]

def apply_admin_data():
    global GALLERY, HOME_WORK, FEATURED_REVIEWS, REVIEW_PLATFORMS, HERO_SLIDES
    hs = []
    for sld in load_json("hero.json", {}).get("slides") or []:
        stem = image_stem(sld.get("image", ""))
        if os.path.exists(os.path.join(SRC, "images", stem + ".webp")) or os.path.exists(os.path.join(OUT, "images", stem + ".webp")):
            hs.append((stem, sld.get("alt") or "Windows and doors installed by " + BRAND))
        else: print("WARNING: homepage photo not found:", sld.get("image"))
    if hs: HERO_SLIDES = hs
    plats = load_json("platforms.json", {})
    for p in REVIEW_PLATFORMS:
        d = plats.get(p["key"], {})
        for k in ("url", "score", "widget"):
            if d.get(k) is not None: p[k] = d[k]
        p["stars"] = d.get("stars") or p["stars"]; p["count"] = d.get("count") or p["count"]
    revs = load_json("reviews.json", {}).get("reviews") or []
    if revs:
        FEATURED_REVIEWS = [{"text": r.get("text", ""), "name": (r.get("name", "") + (", " + r["area"] if r.get("area") else "")),
                             "platform": r.get("platform", "Google"), "stars": r.get("stars") or 5} for r in revs if r.get("text")]
    photos = load_json("gallery.json", {}).get("photos") or []
    gal = []
    for ph in photos:
        stem = image_stem(ph.get("image", ""))
        if not (os.path.exists(os.path.join(SRC, "images", stem + ".webp")) or os.path.exists(os.path.join(OUT, "images", stem + ".webp"))):
            print("WARNING: gallery photo not found:", ph.get("image")); continue
        cat = ph.get("category") or "Windows"
        title = ph.get("title") or cat
        if ph.get("area"): title += ", " + ph["area"]
        gal.append((stem, title, cat, slugify(cat), ph.get("alt") or title))
    if gal:
        GALLERY = gal
        HOME_WORK = [g[0] for g in gal[:6]]

def build_admin():
    d = os.path.join(OUT, "admin"); os.makedirs(d, exist_ok=True)
    cats = ["Windows", "Doors", "French doors", "Patio doors", "Bi-fold doors", "Sliding doors", "Conservatories", "Roof lanterns", "Glass & repairs"]
    plat_fields = "".join(f"""
          - label: "{p['name']}"
            name: "{p['key']}"
            widget: object
            fields:
              - {{label: "Profile link (Read all reviews)", name: url, widget: string, required: false}}
              - {{label: "Score shown (e.g. 4.9 or 100%)", name: score, widget: string, required: false}}
              - {{label: "Stars to show (0-5)", name: stars, widget: number, value_type: int, min: 0, max: 5, required: false}}
              - {{label: "Number of reviews", name: count, widget: number, value_type: int, required: false}}
              - {{label: "Official badge / widget code (optional)", name: widget, widget: text, required: false}}""" for p in REVIEW_PLATFORMS)
    open(os.path.join(d, "config.yml"), "w").write(f"""# Admin panel settings (Decap CMS). Sign in with the GitHub account that owns the repository.
backend:
  name: github
  repo: {GITHUB_REPO}
  branch: main
  commit_messages:
    update: "Update {{{{collection}}}} via admin"
media_folder: "src/images/uploads"
public_folder: "/images/uploads"
site_url: {DOMAIN}
locale: en
collections:
  - name: content
    label: "Website content"
    editor: {{preview: false}}
    files:
      - label: "Reviews (shown on the site)"
        name: reviews
        file: data/reviews.json
        fields:
          - label: Reviews
            name: reviews
            widget: list
            summary: "{{{{fields.name}}}} — {{{{fields.platform}}}}"
            fields:
              - {{label: "Customer name (e.g. Sarah K.)", name: name, widget: string}}
              - {{label: "Area (optional, e.g. Croydon)", name: area, widget: string, required: false}}
              - {{label: Platform, name: platform, widget: select, options: ["Google", "MyBuilder", "MyJobQuote"]}}
              - {{label: Stars, name: stars, widget: number, value_type: int, min: 1, max: 5, default: 5}}
              - {{label: "Review text (copy it exactly)", name: text, widget: text}}
              - {{label: "Date (optional)", name: date, widget: string, required: false}}
      - label: "Homepage slideshow (house photos)"
        name: hero
        file: data/hero.json
        fields:
          - label: "Slides (change every 2 seconds)"
            name: slides
            widget: list
            summary: "{{{{fields.alt}}}}"
            fields:
              - {{label: "Photo (landscape works best)", name: image, widget: image, choose_url: false}}
              - {{label: "Short description for Google (e.g. Grey bi-fold doors, Croydon)", name: alt, widget: string}}
      - label: "Real results (before & after)"
        name: before_after
        file: data/before_after.json
        fields:
          - label: "Before & after pairs (up to 3 shown)"
            name: items
            widget: list
            summary: "{{{{fields.title}}}}"
            fields:
              - {{label: "Title (e.g. Misted glass replaced in the same frame)", name: title, widget: string}}
              - {{label: "Area (e.g. Ilford)", name: area, widget: string}}
              - {{label: "One-line description of the job", name: description, widget: string}}
              - {{label: "Show on service page", name: service, widget: select, options: {json.dumps([x["slug"] for x in SERVICES])}, required: false}}
              - {{label: "Before photo", name: before, widget: image, choose_url: false}}
              - {{label: "After photo (same angle if possible)", name: after, widget: image, choose_url: false}}
      - label: "Configurator size rules (mm)"
        name: configurator
        file: data/configurator.json
        fields:
          - label: Windows
            name: windows
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
          - label: French doors
            name: french
            widget: object
            fields:
              - {{label: "Smallest pair of doors (total width)", name: door_min, widget: number, value_type: int}}
              - {{label: "Largest pair of doors (total width)", name: door_max, widget: number, value_type: int}}
              - {{label: "Smallest side panel", name: side_min, widget: number, value_type: int}}
          - label: Bi-fold doors
            name: bifold
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
          - label: Sliding doors
            name: sliding
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
      - label: "Recent work photos"
        name: gallery
        file: data/gallery.json
        fields:
          - label: Photos
            name: photos
            widget: list
            summary: "{{{{fields.title}}}}"
            fields:
              - {{label: Photo, name: image, widget: image, choose_url: false}}
              - {{label: "Title (e.g. Bi-fold doors)", name: title, widget: string}}
              - {{label: Category, name: category, widget: select, options: {json.dumps(cats)}}}
              - {{label: "Area (e.g. Croydon)", name: area, widget: string, required: false}}
              - {{label: "Short description for Google (alt text)", name: alt, widget: string, required: false}}
      - label: "Review sites (ratings and links)"
        name: platforms
        file: data/platforms.json
        fields:{plat_fields}
""")
    open(os.path.join(d, "index.html"), "w").write(f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Admin | {BRAND}</title><link rel="icon" href="../favicon.png"></head>
<body><script src="https://unpkg.com/decap-cms@^3.0.0/dist/decap-cms.js"></script></body></html>""")

def build_netlify_files():
    open(os.path.join(ROOT, "netlify.toml"), "w").write("""# Netlify builds the site from this repository on every change (including edits made in /admin).
[build]
  command = "python3 build.py"
  publish = "dist"

[build.environment]
  PYTHON_VERSION = "3.11"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=604800"
[[headers]]
  for = "/images/*"
  [headers.values]
    Cache-Control = "public, max-age=2592000"
[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
""")
    open(os.path.join(ROOT, "requirements.txt"), "w").write("Pillow>=10\n")
    lines = [f"/{old.lstrip('/')}  /{new}  301!" for old, new in REDIRECTS.items()]
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(lines) + ("\n" if lines else ""))

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    process_uploads(); apply_admin_data()
    build_home(); build_design(); build_services(); build_areas(); build_work(); build_reviews(); build_about()
    build_contact(); build_thanks(); build_privacy(); build_cookies(); build_terms(); build_blog(); build_404(); build_redirects(); build_seo_files(); build_admin(); build_netlify_files()
    print(f"Built {len(PAGES)} indexable pages into {OUT}")
