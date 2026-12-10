#!/usr/bin/env python3
"""Finova static-site builder.

Generates every .html page in the repository root from the shared partials
below (header, footer, SEO tags, structured data). Edit the content here and run:

    python3 tools/build.py

No dependencies beyond Python 3.8+.
"""
import json, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ site data
import hashlib as _h, pathlib as _pl
_R=_pl.Path(__file__).resolve().parent.parent
ASSET_V=_h.md5((_R/"assets/css/style.css").read_bytes()+(_R/"assets/js/main.js").read_bytes()).hexdigest()[:8]
SITE = "https://finova-ks.com"          # <- change if the domain is different
NAME = "Finova"
LEGAL_NAME = "FINOVA L.L.C."
PHONE = "+383 44 509 798"                # Faruk Prebeza
PHONE_RAW = "+38344509798"
PHONE2 = "+383 44 288 017"               # Burim Selmani
PHONE2_RAW = "+38344288017"
EMAIL = "info@finova-ks.com"
STREET = "Rr. “Tirana”, Hyrja F, Nr. 23, Kati 9"
CITY = "Prishtinë"
ZIP = "10000"
GEO = (42.6582186, 21.1517837)
FOUNDED = "2014"
EXPERIENCE = "20"                        # vite përvojë e ekipit
CLIENTS = "150"
HOURS = "E hënë – E premte · 09:00 – 17:00"
MAP_EMBED = f"https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=17&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={GEO[0]}%2C{GEO[1]}"
TEAM = [  # (emri, pozita, licenca/kualifikime, inicialet)
    ("Faruk Prebeza", "Partner i Auditimit", "Auditor ligjor · Licenca KKRF nr. 40 · Ekspert tatimor", "FP", PHONE, PHONE_RAW),
    ("Burim Selmani", "Partner i Auditimit", "Auditor ligjor · Licenca KKRF nr. 148", "BS", PHONE2, PHONE2_RAW),
]
SOCIAL = {  # add real profile URLs; empty ones are hidden
    "linkedin": "",
    "facebook": "",
    "instagram": "",
}

# ------------------------------------------------------------------ icons
I = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M9 7h6"/>',
 "percent": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
 "wallet": '<rect x="3" y="6" width="18" height="14" rx="3"/><path d="M3 10h18M16 15h2"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6"/><circle cx="17" cy="7" r="2.5"/><path d="M22 18c0-2.5-2-4.5-5-4.5"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "store": '<path d="M4 9l1.5-5h13L20 9M4 9v11h16V9M4 9h16M9 20v-6h6v6"/>',
 "factory": '<path d="M3 21V10l6 4V10l6 4V6l6 3v12z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
 "crane": '<path d="M5 21V4l14 4H5M9 21h6M12 8v6M10 14h4v3h-4z"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "heart": '<path d="M12 20s-8-4.8-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6.2-8 11-8 11z"/>',
 "rocket": '<path d="M12 15l-3-3c1-5 4.5-8.5 11-9-.5 6.5-4 10-9 11z"/><path d="M9 12H5l3-4h4M12 15v4l4-3v-4M6 18c-1 1-1.5 3-1.5 3s2-.5 3-1.5"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" fill="currentColor" stroke="none"/>',
 "linkedin": '<path d="M4 9h4v11H4zM6 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM10 9h4v1.6c.6-1 1.9-1.9 3.8-1.9 3.4 0 4.2 2.2 4.2 5V20h-4v-5.4c0-1.3 0-3-1.8-3S14 13 14 14.5V20h-4z" fill="currentColor" stroke="none"/>',
 "facebook": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z" fill="currentColor" stroke="none"/>',
 "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/>',
}
def ic(name, size=None, cls=""):
    s = f' width="{size}" height="{size}"' if size else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c}{s} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')
ARROW = ic("arrow")

LOGO = ('<svg viewBox="398 370 1206 352" role="img" aria-label="Finova"><g fill="currentColor" fill-rule="evenodd">'
 '<path d="M430,712 L430,520 L402,520 L402,460 L430,460 A90,85 0 0 1 520,375 L555,375 L555,442 L520,442 A23,18 0 0 0 497,460 L555,460 L555,520 L497,520 L497,712 Z"/>'
 '<path d="M570,548 L638,518 L638,712 L570,712 Z"/>'
 '<path d="M654,712 L654,460 L770,460 A108,108 0 0 1 878,568 L878,712 L810,712 L810,572 A44,44 0 0 0 722,572 L722,712 Z"/>'
 '<path d="M890,586 a133,133 0 1 0 266,0 a133,133 0 1 0 -266,0 Z M962,586 a61,61 0 1 0 122,0 a61,61 0 1 0 -122,0 Z"/>'
 '<path d="M1132,460 L1202,460 L1249,595 L1297,460 L1367,460 L1282,712 L1215,712 Z"/>'
 '<path d="M1531,460 L1600,460 L1600,712 L1531,712 L1531,701 A130,130 0 1 1 1531,471 Z M1409,586 a61,61 0 1 0 122,0 a61,61 0 1 0 -122,0 Z"/>'
 '</g><path fill="#27E39A" d="M570,460 L638,460 L638,494 L570,524 Z"/></svg>')

IMG = {  # name: (full w, h, small w, h)
 "accountant": (1125, 750, 640, 427), "audit": (1125, 750, 640, 427), "payroll": (1125, 750, 640, 427),
 "tax": (1125, 750, 640, 427), "advice": (500, 750, 400, 600), "calc": (500, 750, 400, 600),
 "meeting": (1260, 709, 640, 360), "team": (1260, 709, 640, 360),
}
def img(name, alt, sizes="(max-width: 820px) 100vw, 50vw", eager=False, cls=""):
    w, h, sw, sh = IMG[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="images/{name}.webp" srcset="images/{name}-sm.webp {sw}w, images/{name}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{H.escape(alt)}" {load} decoding="async">')

# ------------------------------------------------------------------ structured data
BUSINESS = {
  "@type": ["AccountingService", "ProfessionalService"],
  "@id": f"{SITE}/#business",
  "name": NAME,
  "legalName": LEGAL_NAME,
  "alternateName": "Finova Auditim & Kontabilitet",
  "description": "Kompani auditimi, kontabiliteti dhe këshillimi tatimor në Prishtinë, Kosovë. Auditorë ligjorë të licencuar nga KKRF, anëtarë të SCAAK dhe IKAF.",
  "url": f"{SITE}/",
  "logo": f"{SITE}/images/logo.png",
  "image": f"{SITE}/images/og-image.png",
  "telephone": PHONE_RAW,
  "email": EMAIL,
  "foundingDate": FOUNDED,
  "currenciesAccepted": "EUR",
  "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY,
              "postalCode": ZIP, "addressCountry": "XK"},
  "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
  "hasMap": MAP_LINK,
  "areaServed": {"@type": "Country", "name": "Kosovë"},
  "availableLanguage": ["sq", "en"],
  "knowsAbout": ["Auditim i pasqyrave financiare", "Rishikim i pasqyrave financiare (ISRE)", "Kontabilitet dhe raportim financiar",
                 "Tatimi mbi vlerën e shtuar (TVSH)", "Tatimi në të ardhura", "SNRF / IFRS", "SNK / IAS",
                 "Standardet Ndërkombëtare të Auditimit (SNA/ISA)", "Kontroll i brendshëm", "Analiza financiare"],
  "memberOf": [{"@type": "Organization", "name": "SCAAK", "url": "https://www.scaak.org/"},
               {"@type": "Organization", "name": "IKAF", "url": "https://www.ikaf.org/"}],
  "employee": [{"@type": "Person", "name": n, "jobTitle": r, "description": q} for n, r, q, *_ in TEAM],
  "numberOfEmployees": {"@type": "QuantitativeValue", "value": len(TEAM)},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
     "opens": "09:00", "closes": "17:00"}],
  "contactPoint": [{"@type": "ContactPoint", "telephone": t, "email": EMAIL, "name": n,
                    "contactType": "customer service", "availableLanguage": ["sq", "en"]} for n, _, _, _, _, t in TEAM],
  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Shërbimet e Finova", "itemListElement": [
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{SITE}/sherbimet.html#{a}"}}
     for n, a in [("Auditim dhe siguri", "auditim"), ("Kontabilitet dhe raportim financiar", "kontabilitet"),
                  ("Këshillim tatimor", "tatime"), ("Këshillim financiar", "keshillim")]]},
}
sameas = [u for u in SOCIAL.values() if u]
if sameas: BUSINESS["sameAs"] = sameas
WEBSITE = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": NAME,
           "inLanguage": "sq", "publisher": {"@id": f"{SITE}/#business"}}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{u}"} for i, (n, u) in enumerate(trail)]}

# ------------------------------------------------------------------ partials
NAV = [("index.html", "Ballina"), ("sherbimet.html", "Shërbimet"), ("rreth-nesh.html", "Rreth nesh"), ("kontakt.html", "Kontakt")]

def head(title, desc, path, ld=(), page_type="WebPage", preload=None, noindex=False):
    url = f"{SITE}/{'' if path == 'index.html' else path}"
    graph = [BUSINESS, WEBSITE, {"@type": page_type, "@id": url + "#webpage", "url": url, "name": title,
             "description": desc, "inLanguage": "sq", "isPartOf": {"@id": f"{SITE}/#website"},
             "about": {"@id": f"{SITE}/#business"}}] + list(ld)
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    pre = ""
    if preload:
        n = preload; w, h, sw, sh = IMG[n]
        pre = (f'<link rel="preload" as="image" href="images/{n}.webp" imagesrcset="images/{n}-sm.webp {sw}w, '
               f'images/{n}.webp {w}w" imagesizes="(max-width: 1080px) 100vw, 33vw">\n')
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    return f'''<!doctype html>
<html lang="sq" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="sq" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="theme-color" content="#ffffff">
<meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="XK"><meta name="geo.placename" content="{CITY}">
<meta name="geo.position" content="{GEO[0]};{GEO[1]}"><meta name="ICBM" content="{GEO[0]}, {GEO[1]}">
<meta property="og:type" content="website">
<meta property="og:locale" content="sq_AL">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Finova: auditim, kontabilitet dhe këshillim tatimor në Prishtinë">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{H.escape(title)}">
<meta name="twitter:description" content="{H.escape(desc)}">
<meta name="twitter:image" content="{SITE}/images/og-image.png">
<link rel="icon" href="images/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/poppins-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/poppins-400.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="assets/css/style.css?v={ASSET_V}">
<script>document.documentElement.className='js'</script>
<script src="assets/js/main.js?v={ASSET_V}" defer></script>
<script type="application/ld+json">{ld_json}</script>
</head>
<body>
<a class="skip" href="#main">Kalo te përmbajtja</a>
<div class="progress" aria-hidden="true"></div>
'''

def header(active):
    links = "".join(f'<a href="{u}"{" aria-current=page" if u == active else ""}>{t}</a>' for u, t in NAV)
    dlinks = "".join(f'<a href="{u}"{" aria-current=page" if u == active else ""}>{t}<small>0{i+1}</small></a>' for i, (u, t) in enumerate(NAV))
    return f'''<header class="site-header">
  <div class="bar"><div class="inner">
    <a class="logo" href="index.html" aria-label="Finova, ballina">{LOGO}</a>
    <nav class="nav" aria-label="Kryesore">{links}</nav>
    <div class="header-cta">
      <a class="btn btn--navy btn--sm" href="kontakt.html">Na kontaktoni {ARROW}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Hap menunë"><span></span></button>
    </div>
  </div></div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <nav aria-label="Menuja mobile">{dlinks}<a href="privatesia.html">Privatësia<small>05</small></a></nav>
  <div class="drawer-foot">
    <a class="btn" href="kontakt.html">Na kontaktoni {ARROW}</a>
    <a class="btn btn--glass" href="tel:{PHONE_RAW}">{ic("phone")} {PHONE}</a>
  </div>
</div>
'''

def footer():
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{k.title()}">{ic(k)}</a>' for k, u in SOCIAL.items() if u)
    soc_html = f'<div class="socials">{soc}</div>' if soc else ""
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="top">
      <div class="col brand" data-reveal="up">
        <a class="logo" href="index.html" aria-label="Finova, ballina" style="margin-bottom:6px">{LOGO}</a>
        <p>Auditim, kontabilitet dhe këshillim tatimor në Prishtinë. Auditorë ligjorë të licencuar nga KKRF, anëtarë të SCAAK dhe IKAF.</p>
        {soc_html}
      </div>
      <div class="col" data-reveal="up" style="--d:.08s"><span class="ttl">Shërbimet</span>
        <a href="sherbimet.html#auditim">Auditim dhe siguri</a><a href="sherbimet.html#kontabilitet">Kontabilitet</a>
        <a href="sherbimet.html#tatime">Këshillim tatimor</a><a href="sherbimet.html#keshillim">Këshillim financiar</a></div>
      <div class="col" data-reveal="up" style="--d:.16s"><span class="ttl">Kompania</span>
        <a href="rreth-nesh.html">Rreth nesh</a><a href="rreth-nesh.html#ekipi">Ekipi</a><a href="rreth-nesh.html#karriera">Karriera</a>
        <a href="sherbimet.html#pyetje">Pyetje të shpeshta</a><a href="kontakt.html">Kontakt</a></div>
      <div class="col" data-reveal="up" style="--d:.24s"><span class="ttl">Kontakt</span>
        <address style="font-style:normal;display:grid;gap:12px">
          <a href="{MAP_LINK}" target="_blank" rel="noopener">{STREET}, {ZIP} {CITY}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
          <a href="tel:{PHONE_RAW}">{PHONE}</a>
          <a href="tel:{PHONE2_RAW}">{PHONE2}</a>
        </address>
        <span>{HOURS}</span></div>
    </div>
    <div class="bottom">
      <span>© <span data-year>2026</span> {LEGAL_NAME} Të gjitha të drejtat e rezervuara.</span>
      <span><a href="privatesia.html">Politika e privatësisë</a> · <a href="privatesia.html#kushtet">Kushtet e përdorimit</a></span>
    </div>
  </div>
  <div class="chips" aria-hidden="true"></div>
</footer>
<div class="mbar" aria-label="Veprime të shpejta">
  <a href="tel:{PHONE_RAW}">{ic("phone")} Telefono</a>
  <a href="kontakt.html">Na shkruani {ARROW}</a>
</div>
<button class="to-top" type="button" aria-label="Kthehu në krye">{ic("up")}</button>
</body>
</html>
'''

def cta(title="Gati për një bilanc që barazohet?", text="Na tregoni për biznesin tuaj dhe ju përgatisim një ofertë të personalizuar."):
    return f'''<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta" data-reveal="mask">
      <div class="stack">
        <span class="eyebrow eyebrow--dark">Na kontaktoni</span>
        <h2 data-split>{title}</h2>
        <p class="lead">{text}</p>
        <div class="cta-actions">
          <a class="btn" href="kontakt.html">Kërkoni ofertë {ARROW}</a>
          <a class="btn btn--glass" href="tel:{PHONE_RAW}">{ic("phone")} {PHONE}</a>
        </div>
      </div>
      <div class="seal" aria-hidden="true">
        <svg viewBox="0 0 200 200"><defs><path id="sealPath" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs>
          <circle cx="100" cy="100" r="96" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.25)"/>
          <text fill="#fff" font-size="13" font-weight="600" letter-spacing="5"><textPath href="#sealPath">AUDITIM · KONTABILITET · TATIME · KËSHILLIM ·</textPath></text></svg>
        <div class="mid glass"><span><b>{EXPERIENCE}+</b>vite<br>përvojë</span></div>
      </div>
    </div>
  </div>
</section>
'''

def faq_html(items):
    return '<div class="faq" data-stagger=".08">' + "".join(
        f'<details data-reveal="up"><summary>{H.escape(q)}<i aria-hidden="true"></i></summary><div class="ans">{H.escape(a)}</div></details>'
        for q, a in items) + '</div>'

def write(name, content):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content.encode()) // 1024, "KB")

# ------------------------------------------------------------------ content
SERVICES = [
 ("auditim", "Auditim dhe siguri", "doc", "audit", "Opinion i pavarur mbi pasqyrat tuaja",
  "Auditim i pasqyrave financiare sipas Standardeve Ndërkombëtare të Auditimit (SNA/ISA), rishikim sipas ISRE dhe angazhime të tjera sigurie. Afati përcaktohet sipas madhësisë, kompleksitetit dhe gatishmërisë së dokumentacionit.",
  ["Auditim i pasqyrave financiare", "Rishikim i pasqyrave financiare", "Angazhime të tjera sigurie", "Kontroll i brendshëm"], ("SNA", "ISA · ISRE · ISQM")),
 ("kontabilitet", "Kontabilitet dhe raportim financiar", "book", "accountant", "Libra të rregullt dhe pasqyra të qarta",
  "Regjistrime kontabël, rakordime, mbyllje periodike dhe përgatitje e pasqyrave financiare sipas SNRF/IFRS, SNK/IAS ose SNRF për NVM, sipas kuadrit të zbatueshëm.",
  ["Regjistrime kontabël", "Rakordime", "Mbyllje periodike", "Pasqyra financiare"], ("SNRF", "IFRS · IAS · NVM")),
 ("tatime", "Këshillim tatimor", "percent", "tax", "Deklarime në kohë, pa surpriza",
  "TVSH, tatim në të ardhura, deklarime periodike dhe këshillim tatimor, në përputhje me legjislacionin e Kosovës dhe me kufizimet e pavarësisë.",
  ["TVSH", "Tatimi në të ardhura", "Deklarime periodike", "Këshillim tatimor"], ("ATK", "deklarime në kohë")),
 ("keshillim", "Këshillim financiar", "chart", "advice", "Vendime të bazuara në numra",
  "Buxhetim, analiza financiare, flukse monetare dhe vlerësim biznesi, për vendime të informuara mbi rritjen, investimet dhe financimin.",
  ["Buxhetim", "Analiza financiare", "Flukse monetare", "Vlerësim biznesi"], ("Analiza", "për vendime të sigurta")),
]

FAQ_HOME = [
 ("Çfarë shërbimesh ofron Finova?", "Finova ofron auditim dhe siguri (auditim dhe rishikim i pasqyrave financiare), kontabilitet dhe raportim financiar, këshillim tatimor (TVSH, tatim në të ardhura, deklarime) dhe këshillim financiar (buxhetim, analiza, flukse monetare, vlerësim biznesi). Çdo kombinim shërbimesh kontrollohet për pavarësinë."),
 ("A janë auditorët tuaj të licencuar?", "Po. Partnerët Faruk Prebeza (licenca nr. 40) dhe Burim Selmani (licenca nr. 148) janë auditorë ligjorë të licencuar nga Këshilli i Kosovës për Raportim Financiar (KKRF) dhe anëtarë të SCAAK dhe IKAF. Punojmë sipas SNA/ISA, ISRE, ISQM dhe SNRF/IFRS."),
 ("Çfarë dallimi ka auditimi nga rishikimi?", "Auditimi ofron siguri të arsyeshme mbi pasqyrat financiare, ndërsa rishikimi ofron siguri të kufizuar. Ju ndihmojmë të zgjidhni angazhimin që kërkohet për rastin tuaj."),
 ("Si caktohet tarifa?", "Nuk kemi çmime publike. Tarifa caktohet sipas fushëveprimit, vëllimit dhe kompleksitetit të punës. Oferta përgatitet pasi marrim informacionin e nevojshëm dhe vlerësojmë angazhimin."),
 ("Ku ndodhet zyra e Finova?", f"Zyra jonë ndodhet në {STREET}, {ZIP} {CITY}. Jemi të hapur të hënën deri të premten 09:00–17:00; në festat zyrtare zyra është e mbyllur."),
]
FAQ_SVC = [
 ("Sa zgjat një auditim?", "Afati përcaktohet sipas madhësisë së biznesit, kompleksitetit dhe gatishmërisë së dokumentacionit. E përcaktojmë qartë në ofertë, para fillimit të punës."),
 ("Kur i marr pasqyrat mujore?", "Sipas marrëveshjes dhe pasi të dorëzohet dokumentacioni i plotë për periudhën."),
 ("Çfarë dokumentesh duhen?", "Lista e dokumenteve përcaktohet pas konsultimit fillestar, sipas shërbimit dhe situatës së biznesit tuaj."),
 ("A ofroni shërbime tatimore?", "Po, sipas nevojës dhe brenda kufizimeve të pavarësisë: TVSH, tatim në të ardhura, deklarime periodike dhe këshillim tatimor."),
 ("Për cilat industri punoni?", "Tregti, prodhim, ndërtim, shërbime, OJQ, institucione publike dhe të tjera."),
]
FAQ_CONTACT = [
 ("Sa shpejt më ktheni përgjigje?", "Brenda 48 orëve të punës. Për afate urgjente tatimore, na telefononi direkt."),
 ("Si përgatitet oferta?", "Pasi na tregoni për biznesin dhe nevojat tuaja, vlerësojmë angazhimin dhe ju dërgojmë një ofertë të personalizuar."),
 ("Çfarë dokumentesh duhet të sjell?", "Lista përcaktohet pas konsultimit fillestar. Zakonisht nisim me certifikatën e regjistrimit të biznesit dhe pasqyrat ose deklaratat e fundit."),
]

STANDARDS = ["SNA / ISA", "ISRE", "ISQM", "SNRF / IFRS", "SNK / IAS", "SNRF për NVM", "Licencuar nga KKRF", "Anëtarë të SCAAK", "Anëtarë të IKAF"]

# ------------------------------------------------------------------ pages
def page_index():
    pillars = "".join(f'''<div class="p" data-reveal="up"><span class="icon icon--glass">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>''' for i, t, d in [
        ("doc", "Auditim dhe siguri", "Auditim dhe rishikim i pasqyrave financiare, sipas standardeve ndërkombëtare."),
        ("book", "Kontabilitet", "Regjistrime, rakordime, mbyllje periodike dhe pasqyra financiare."),
        ("percent", "Këshillim tatimor", "TVSH, tatim në të ardhura dhe deklarime në kohë.")])
    marquee = "".join(f"<span>{s}</span>" for s in STANDARDS * 2)
    svc_cards = "".join(f'''<a class="svc-card" href="sherbimet.html#{a}" data-reveal="up">
        {img(im, t, "(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 25vw")}
        <div class="glass"><span class="num">0{n+1}</span><h3>{t}</h3><p>{sub}</p>
        <span class="more">Mëso më shumë <i>{ic("arrow")}</i></span></div></a>''' for n, (a, t, _, im, sub, *_r) in enumerate(SERVICES))
    why = "".join(f'''<div class="card" data-reveal="up"><span class="icon">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>''' for i, t, d in [
        ("shield", "Të licencuar dhe të pavarur", "Auditorë ligjorë të licencuar nga KKRF, anëtarë të SCAAK dhe IKAF. Pavarësia kontrollohet për çdo angazhim."),
        ("clock", "100% afate të respektuara", "Deklaratat dhe raportet dorëzohen në kohë. Ju njoftojmë paraprakisht për çdo afat."),
        ("mail", "Përgjigje brenda 48 orëve", "Çdo kërkesë merr përgjigje brenda 48 orëve të punës."),
        ("users", "Partnerët, drejtpërdrejt", "Punoni direkt me partnerët e auditimit, jo me ndërmjetës."),
        ("lock", "Konfidencialitet", "Të dhënat financiare trajtohen me konfidencialitet të plotë dhe sipas kërkesave etike."),
        ("target", f"{EXPERIENCE}+ vite përvojë", "Ekip profesional me përvojë në tregti, prodhim, ndërtim, shërbime, OJQ dhe institucione publike.")])
    cal = "".join(f'''<div class="cal-item glass" data-reveal="up"><div class="day"><b>{d}</b><span>{m}</span></div><h3>{t}</h3><p>{x}</p></div>''' for d, m, t, x in [
        ("15", "çdo muaj", "Tatimi në paga & Trusti", "Deri më 15 të muajit pasues."),
        ("20", "çdo muaj", "Deklarata e TVSH-së", "Deri më 20 të muajit pasues."),
        ("15", "pas tremujorit", "Këstet tremujore", "Afati orientues: deri më 15 të muajit pas tremujorit."),
        ("31", "mars", "Deklarata vjetore", "Deri më 31 mars të vitit pasues, sipas detyrimit përkatës.")])
    steps = "".join(f'''<div class="step" data-step><span class="n">0{i+1}</span><div><h3>{t}</h3><p>{d}</p></div></div>''' for i, (t, d) in enumerate([
        ("Konsultimi", "Dëgjojmë biznesin tuaj dhe kuptojmë çfarë ju duhet."),
        ("Oferta", "Vlerësojmë angazhimin dhe ju dërgojmë një ofertë të personalizuar."),
        ("Puna", "Kryejmë angazhimin sipas standardeve dhe afateve të dakorduara."),
        ("Raporti", "Dorëzojmë rezultatet në gjuhë të qartë, me hapa konkretë.")]))
    return head("Finova · Auditim, Kontabilitet & Këshillim Tatimor në Prishtinë",
                "Finova L.L.C.: auditorë ligjorë të licencuar nga KKRF në Prishtinë. Auditim dhe siguri, kontabilitet, këshillim tatimor dhe financiar për biznese në Kosovë.",
                "index.html", [faq_ld(FAQ_HOME)], preload=None) + header("index.html") + f'''
<main id="main">
<section class="hero">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="hero-copy">
      <span class="eyebrow intro" style="--d:.05s">Fin + Nova · Auditim &amp; Kontabilitet</span>
      <h1 class="intro" style="--d:.15s">Financa,<br>e lexuar <span class="accent underline">ndryshe.</span></h1>
      <p class="lead intro" style="--d:.3s;max-width:540px">Auditim, kontabilitet dhe këshillim tatimor në Prishtinë, për bizneset që duan numra të qartë dhe vendime të sigurta.</p>
      <div class="hero-actions intro" style="--d:.45s">
        <a class="btn" href="kontakt.html">Na kontaktoni {ARROW}</a>
        <a class="btn btn--ghost" href="sherbimet.html">Shërbimet tona</a>
      </div>
      <div class="hero-meta intro" style="--d:.6s">
        <div><b><span data-count="{EXPERIENCE}">{EXPERIENCE}</span>+</b><small>Vite përvojë</small></div>
        <div><b><span data-count="{CLIENTS}">{CLIENTS}</span>+</b><small>Biznese klientë</small></div>
        <div class="lic">{ic("shield")}<span>Auditorë ligjorë<br>të licencuar nga KKRF</span></div>
      </div>
    </div>
    <div class="scene intro-pop" style="--d:.3s" aria-hidden="true">
      <div data-depth=".4" style="position:absolute;inset:0">
        <div class="core">
          <div class="core-head"><span class="core-chip">{ic("up",12)} +12%</span></div>
          <div class="core-num">€ 218,420</div>
          <svg class="chart" viewBox="0 0 300 110" preserveAspectRatio="none">
            <defs><linearGradient id="gArea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27E39A" stop-opacity=".45"/><stop offset="1" stop-color="#27E39A" stop-opacity="0"/></linearGradient></defs>
            <path class="area" d="M0,95 C30,90 45,70 75,72 S120,50 150,55 S200,30 225,34 S270,12 300,8 L300,110 L0,110 Z"/>
            <path class="line" d="M0,95 C30,90 45,70 75,72 S120,50 150,55 S200,30 225,34 S270,12 300,8"/>
          </svg>
          <div class="bars"><i style="height:40%;animation-delay:1.2s"></i><i style="height:55%;animation-delay:1.3s"></i><i style="height:48%;animation-delay:1.4s"></i><i style="height:70%;animation-delay:1.5s"></i><i style="height:62%;animation-delay:1.6s"></i><i style="height:90%;animation-delay:1.7s"></i></div>
        </div>
      </div>
      <div data-depth="1" style="position:absolute;inset:0">
        <div class="float-card fc-1"><span class="ic">{ic("shield")}</span><span><b>Raporti i auditit</b><small>Përfunduar · dorëzuar</small></span></div>
      </div>
      <div data-depth="1.4" style="position:absolute;inset:0">
        <div class="float-card fc-2"><span class="ic">{ic("check")}</span><span><b>Bilanci u barazua</b><small>Aktivet = Detyrimet + Kapitali</small></span></div>
      </div>
      <div data-depth=".8" style="position:absolute;inset:0">
        <div class="float-card fc-3"><span class="ic">{ic("bell")}</span><span><span data-deadline-day="20"><b>–</b></span><small style="color:inherit;opacity:.8">deri te afati i TVSH-së</small></span></div>
      </div>
    </div>
  </div>
</section>

<section class="overlap">
  <div class="wrap pillars">
    <div class="pill-photo" data-reveal="up">
      {img("meeting", "Ekspertët e Finova në takim me një klient", "(max-width: 1080px) 100vw, 33vw")}
      <a class="glass" href="#procesi"><b>Si punojmë?</b><span class="link" style="color:var(--green)">Shiko procesin {ARROW}</span></a>
    </div>
    <div class="pill-panel" data-stagger=".12">{pillars}</div>
  </div>
</section>

<section class="section" style="padding-bottom:40px">
  <div class="marquee" aria-label="Standardet dhe institucionet me të cilat punojmë"><div class="track">{marquee}</div></div>
</section>

<section class="section" id="rreth" style="padding-top:60px">
  <div class="wrap split">
    <div class="photo-stack" data-reveal="up">
      <div class="main">{img("team", "Zyra e Finova në Prishtinë", "(max-width: 820px) 100vw, 50vw")}</div>
      <div class="badge"><b>KKRF</b>Auditorë ligjorë<br>të licencuar</div>
      <div class="note glass-light">
        <small>NJË DETAJ. DY KUPTIME.</small>
        <p><b>01 Rritja.</b> E matur, jo e supozuar.</p>
        <p><b>02 Pavarësia.</b> Afër klientit, por gjithmonë i ndarë prej tij.</p>
      </div>
    </div>
    <div class="stack">
      <span class="eyebrow" data-reveal="up">Rreth nesh</span>
      <h2 data-split>Rreptësia e numrave. Qartësia e fjalëve.</h2>
      <p class="lead" data-reveal="up">FIN është disiplina: llogaria, rregulli, përgjegjësia. NOVA është mënyra: e qartë, bashkëkohore, njerëzore. Që nga {FOUNDED}, Finova i bashkon të dyja në çdo raport që dorëzon.</p>
      <div class="mv" data-stagger=".12">
        <div class="card" data-reveal="up"><h3>Misioni</h3><p>Të ofrojmë shërbime profesionale në auditim, kontabilitet dhe këshillim, duke ndihmuar bizneset të përmirësojnë raportimin financiar dhe vendimmarrjen.</p></div>
        <div class="card" data-reveal="up"><h3>Vizioni</h3><p>Të jemi një partner profesional i besueshëm për bizneset në Kosovë, i dalluar për cilësi, integritet dhe qasje bashkëkohore.</p></div>
      </div>
      <div data-reveal="up"><a class="btn btn--navy" href="rreth-nesh.html">Njihuni me ekipin {ARROW}</a></div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:20px" aria-label="Finova në shifra">
  <div class="wrap stats" data-stagger=".1">
    <div class="stat" data-reveal="up"><b><span data-count="{EXPERIENCE}">{EXPERIENCE}</span><sup>+</sup></b><span>Vite përvojë e ekipit</span></div>
    <div class="stat" data-reveal="up"><b><span data-count="{CLIENTS}">{CLIENTS}</span><sup>+</sup></b><span>Biznese klientë</span></div>
    <div class="stat" data-reveal="up"><b><span data-count="{len(TEAM)}">{len(TEAM)}</span></b><span>Auditorë ligjorë të licencuar</span></div>
    <div class="stat" data-reveal="up"><b><span data-count="100">100</span><sup>%</sup></b><span>Afate të respektuara</span></div>
  </div>
</section>

<section class="section section--soft">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head head--split">
      <div><span class="eyebrow" data-reveal="up">Shërbimet</span>
        <h2 data-split>Shërbime financiare që mbajnë bilancin në rregull</h2></div>
      <div class="stack" style="gap:16px;max-width:360px" data-reveal="up">
        <p class="lead">Nga regjistrimi i parë kontabël deri te raporti i auditimit: një ekip, një standard.</p>
        <a class="btn" href="sherbimet.html">Të gjitha shërbimet {ARROW}</a>
      </div>
    </div>
    <div class="svc" data-stagger=".12">{svc_cards}</div>
  </div>
</section>

<section class="section">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head center"><span class="eyebrow" data-reveal="up">Pse Finova</span>
      <h2 data-split>Një partner, jo vetëm një kontabilist</h2>
      <p class="lead" data-reveal="up">Bizneset na zgjedhin për saktësinë. Na qëndrojnë për mënyrën si punojmë.</p></div>
    <div class="grid g-3" data-stagger=".08">{why}</div>
  </div>
</section>

<section class="section section--soft" id="procesi">
  <div class="wrap" style="display:grid;gap:56px">
    <div class="head"><span class="eyebrow" data-reveal="up">Procesi</span>
      <h2 data-split>Katër hapa, asnjë boshllëk në llogari</h2></div>
    <div class="process" data-progress>{steps}</div>
  </div>
</section>

<section class="section section--navy on-dark">
  <div class="wrap" style="position:relative;display:grid;gap:44px">
    <div class="head head--split">
      <div><span class="eyebrow eyebrow--dark" data-reveal="up">Kalendari tatimor</span>
        <h2 data-split>Afatet që nuk duhet t’i harroni</h2></div>
      <div class="countdown glass" data-reveal="up" data-deadline-day="20">{ic("clock",20)}<span>TVSH-ja e radhës (<span data-deadline-date>20</span>) pas <b>–</b></span></div>
    </div>
    <div class="cal" data-stagger=".1">{cal}</div>
    <p style="font-size:13px;color:rgba(255,255,255,.55)" data-reveal="up">Afatet janë orientuese. Për rastin tuaj specifik, ju njoftojmë ne paraprakisht.</p>
  </div>
</section>

<section class="section">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head center"><span class="eyebrow" data-reveal="up">Pyetje të shpeshta</span>
      <h2 data-split>Përgjigje të shpejta</h2></div>
    {faq_html(FAQ_HOME)}
  </div>
</section>

{cta()}
</main>
''' + footer()


def page_services():
    blocks = "".join(f'''<article class="svc-block" id="{a}" data-reveal="up">
      <div class="svc-media">{img(im, t, "(max-width: 820px) 100vw, 560px")}
        <div class="glass"><b>{k[0]}</b><span>{k[1]}</span></div></div>
      <div class="svc-body">
        <span class="eyebrow">Shërbimi 0{n+1}</span>
        <h2 data-split style="font-size:clamp(28px,3.4vw,40px)">{t}</h2>
        <p style="font-weight:600;font-size:18px">{sub}</p>
        <p class="lead">{desc}</p>
        <ul class="tags">{"".join(f'<li>{x}</li>' for x in tags)}</ul>
        <div><a class="btn btn--navy" href="kontakt.html?sherbimi={a}">Kërkoni ofertë {ARROW}</a></div>
      </div></article>''' for n, (a, t, _, im, sub, desc, tags, k) in enumerate(SERVICES))
    idx = "".join(f'<a href="#{a}">{t}</a>' for a, t, *_ in SERVICES)
    sheets = "".join(f'<div class="sheet"><span>0{4-i}</span>{l}</div>' for i, l in enumerate(["KËSHILLIM", "TATIME", "KONTABILITET", "AUDITIM"]))
    inds = "".join(f'<div class="ind" data-reveal="up"><span class="icon">{ic(i)}</span>{t}</div>' for i, t in [
        ("store", "Tregti"), ("factory", "Prodhim"), ("crane", "Ndërtim"),
        ("brief", "Shërbime"), ("heart", "OJQ"), ("users", "Institucione publike")])
    svc_ld = [{"@type": "Service", "@id": f"{SITE}/sherbimet.html#{a}", "name": t, "serviceType": t, "description": desc,
               "provider": {"@id": f"{SITE}/#business"}, "areaServed": {"@type": "Country", "name": "Kosovë"}}
              for a, t, _, im, sub, desc, tags, k in SERVICES]
    return head("Shërbimet · Auditim, Kontabilitet, Tatime & Këshillim | Finova",
                "Auditim dhe rishikim i pasqyrave financiare, kontabilitet dhe raportim sipas SNRF/IFRS, këshillim tatimor dhe financiar për biznese në Kosovë. Ofertë e personalizuar.",
                "sherbimet.html", [faq_ld(FAQ_SVC), crumbs_ld([("Ballina", ""), ("Shërbimet", "sherbimet.html")])] + svc_ld,
                page_type="CollectionPage") + header("sherbimet.html") + f'''
<main id="main">
<section class="hero hero--short">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="hero-copy">
      <nav class="crumbs intro" aria-label="Breadcrumb"><a href="index.html">Ballina</a><span aria-hidden="true">/</span><span aria-current="page">Shërbimet</span></nav>
      <h1 class="intro" style="--d:.12s">Çdo shërbim,<br>një <span class="accent underline">standard.</span></h1>
      <p class="lead intro" style="--d:.25s;max-width:520px">Katër fusha, një ekip. Çdo kombinim shërbimesh kontrollohet për pavarësinë, sipas licencave dhe kërkesave etike.</p>
      <div class="svc-index intro" style="--d:.4s">{idx}</div>
    </div>
    <div class="ledger intro-pop" style="--d:.3s" aria-hidden="true">{sheets}</div>
  </div>
</section>

<section class="section" style="padding-top:20px">
  <div class="wrap" style="display:grid;gap:28px">{blocks}</div>
</section>

<section class="section section--soft">
  <div class="wrap split">
    <div class="stack">
      <span class="eyebrow" data-reveal="up">Tarifat</span>
      <h2 data-split>Ofertë e personalizuar për çdo biznes</h2>
      <p class="lead" data-reveal="up">Nuk publikojmë çmime fikse, sepse çdo angazhim është i ndryshëm. Tarifa caktohet sipas vëllimit, kompleksitetit dhe fushëveprimit të punës.</p>
      <div data-reveal="up"><a class="btn" href="kontakt.html">Kërkoni ofertë {ARROW}</a></div>
    </div>
    <ul class="check" data-stagger=".1">
      <li data-reveal="up">Na tregoni për biznesin dhe shërbimin që ju duhet</li>
      <li data-reveal="up">Vlerësojmë angazhimin dhe dokumentacionin</li>
      <li data-reveal="up">Ju dërgojmë ofertën me fushëveprimin dhe afatet</li>
      <li data-reveal="up">Auditimi dhe rishikimi kontraktohen veçmas</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap" style="display:grid;gap:44px">
    <div class="head head--split"><div><span class="eyebrow" data-reveal="up">Për kë punojmë</span>
      <h2 data-split>Biznese dhe organizata të çdo lloji</h2></div>
      <p class="lead" style="max-width:380px" data-reveal="up">Njohim rregullat dhe sfidat specifike të secilës industri në Kosovë.</p></div>
    <div class="industries" data-stagger=".08">{inds}</div>
  </div>
</section>

<section class="section section--soft" id="pyetje">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head center"><span class="eyebrow" data-reveal="up">Pyetje të shpeshta</span>
      <h2 data-split>Pyetje që na bëhen shpesh</h2></div>
    {faq_html(FAQ_SVC)}
  </div>
</section>
<div style="height:clamp(72px,10vw,120px)"></div>
{cta("Nuk jeni të sigurt cili shërbim ju duhet?", "Na tregoni për biznesin tuaj dhe ju këshillojmë çfarë kërkohet në rastin tuaj.")}
</main>
''' + footer()


def page_about():
    members = "".join(f'''<div class="member" data-reveal="up"><div class="ph"><span class="init">{i}</span></div>
        <div class="info"><b>{n}</b><span class="role">{r}</span><span>{q}</span>
        <a class="link" href="tel:{tr}">{ic("phone")} {t}</a></div></div>''' for n, r, q, i, t, tr in TEAM)
    vals = "".join(f'<div class="card" data-reveal="up"><span class="icon">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in [
        ("heart", "Integritet", "Veprojmë me ndershmëri në çdo angazhim dhe në çdo raport."),
        ("shield", "Pavarësi dhe objektivitet", "Opinioni ynë është i pavarur. Kjo e bën atë të vlefshëm për ju, bankën dhe institucionet."),
        ("target", "Kompetencë profesionale", "Punojmë sipas SNA/ISA, ISQM dhe SNRF/IFRS, dhe e përditësojmë vazhdimisht njohurinë tonë."),
        ("check", "Kujdes i duhur", "Çdo shifër kontrollohet me kujdes. Gabimet e vogla bëhen probleme të mëdha."),
        ("lock", "Konfidencialitet", "Të dhënat tuaja financiare mbeten vetëm tuajat."),
        ("eye", "Saktësi dhe qartësi", "Shpjegojmë numrat në gjuhë të thjeshtë, pa zhargon të panevojshëm.")])
    return head("Rreth nesh · Ekipi i Finova | Auditorë ligjorë në Prishtinë",
                f"Njihuni me Finova L.L.C.: kompani auditimi dhe kontabiliteti në Prishtinë që nga {FOUNDED}. Partnerë auditimi të licencuar nga KKRF, anëtarë të SCAAK dhe IKAF.",
                "rreth-nesh.html", [crumbs_ld([("Ballina", ""), ("Rreth nesh", "rreth-nesh.html")])], page_type="AboutPage") + header("rreth-nesh.html") + f'''
<main id="main">
<section class="hero hero--short">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="hero-copy">
      <nav class="crumbs intro" aria-label="Breadcrumb"><a href="index.html">Ballina</a><span aria-hidden="true">/</span><span aria-current="page">Rreth nesh</span></nav>
      <h1 class="intro" style="--d:.12s">Njerëz që i duan<br><span class="accent underline">numrat e saktë.</span></h1>
      <p class="lead intro" style="--d:.25s;max-width:540px">Që nga {FOUNDED}, Finova ndihmon bizneset në Kosovë të përmirësojnë raportimin financiar dhe vendimmarrjen, me një ekip që sjell mbi {EXPERIENCE} vite përvojë.</p>
      <div class="hero-meta intro" style="--d:.4s">
        <div><b><span data-count="{EXPERIENCE}">{EXPERIENCE}</span>+</b><small>Vite përvojë</small></div>
        <div><b><span data-count="{len(TEAM)}">{len(TEAM)}</span></b><small>Partnerë auditimi</small></div>
        <div><b><span data-count="{CLIENTS}">{CLIENTS}</span>+</b><small>Klientë</small></div>
      </div>
    </div>
    <div class="pill-photo intro-pop" style="--d:.3s;min-height:420px">
      {img("team", "Zyra e Finova", "(max-width: 1080px) 100vw, 45vw", eager=True)}
      <div class="glass"><b>Prishtinë · Kosovë</b><span style="font-size:14px;opacity:.85">{STREET}</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap" style="display:grid;gap:40px">
    <span class="eyebrow" data-reveal="up">Emri ynë</span>
    <div class="word" data-progress data-fill aria-label="FIN NOVA"><span class="fin" data-reveal="up">FIN</span><span class="nova" data-reveal="up">NOVA</span></div>
    <div class="grid g-2" data-stagger=".12">
      <p class="lead" data-reveal="up"><b style="color:var(--navy)">FIN</b> është disiplina: llogaria, rregulli, përgjegjësia. Është gjithçka që një auditor duhet të jetë: i saktë, i qëndrueshëm, i pavarur.</p>
      <p class="lead" data-reveal="up"><b style="color:var(--navy)">NOVA</b> është mënyra: e qartë, bashkëkohore, njerëzore. Raporte që lexohen dhe ekspertë që përgjigjen.</p>
    </div>
  </div>
</section>

<section class="section section--soft">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="grid g-2" data-stagger=".12">
      <div class="card" data-reveal="up"><span class="eyebrow">Misioni</span><p class="lead" style="margin-top:16px;color:var(--ink)">Të ofrojmë shërbime profesionale në auditim, kontabilitet dhe këshillim, duke ndihmuar bizneset të përmirësojnë raportimin financiar dhe vendimmarrjen.</p></div>
      <div class="card" data-reveal="up"><span class="eyebrow">Vizioni</span><p class="lead" style="margin-top:16px;color:var(--ink)">Të jemi një partner profesional i besueshëm për bizneset në Kosovë, i dalluar për cilësi, integritet dhe qasje bashkëkohore.</p></div>
    </div>
  </div>
</section>

<section class="section values">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head center"><span class="eyebrow" data-reveal="up">Vlerat tona</span>
      <h2 data-split>Parimet që na udhëheqin</h2></div>
    <div class="grid g-3" data-stagger=".08">{vals}</div>
  </div>
</section>

<section class="section section--soft" id="ekipi">
  <div class="wrap" style="display:grid;gap:48px">
    <div class="head head--split"><div><span class="eyebrow" data-reveal="up">Ekipi</span>
      <h2 data-split>Partnerët pas çdo raporti</h2></div>
      <p class="lead" style="max-width:380px" data-reveal="up">Auditorë ligjorë të licencuar nga KKRF, anëtarë të SCAAK dhe IKAF.</p></div>
    <!-- Fotot e ekipit: vendosni <img> brenda .ph (katrore, min. 800x800 px) -->
    <div class="team" data-stagger=".1">{members}</div>
  </div>
</section>

<section class="section">
  <div class="wrap" style="display:grid;gap:40px">
    <div class="head"><span class="eyebrow" data-reveal="up">Licencat dhe standardet</span>
      <h2 data-split>Të licencuar dhe të rregulluar</h2></div>
    <div class="grid g-3" data-stagger=".08">
      <div class="card" data-reveal="up"><span class="icon">{ic("shield")}</span><h3>Licencuar nga KKRF</h3><p>Faruk Prebeza, licenca nr. 40 · Burim Selmani, licenca nr. 148.</p></div>
      <div class="card" data-reveal="up"><span class="icon">{ic("users")}</span><h3>Anëtarësimet</h3><p>Anëtarë të <a class="link" href="https://www.scaak.org/" target="_blank" rel="noopener">SCAAK</a> dhe <a class="link" href="https://www.ikaf.org/" target="_blank" rel="noopener">IKAF</a>.</p></div>
      <div class="card" data-reveal="up"><span class="icon">{ic("book")}</span><h3>Standardet</h3><p>SNA/ISA për auditim, ISRE për rishikim, ISQM për menaxhim të cilësisë; SNRF/IFRS, SNK/IAS dhe SNRF për NVM; legjislacioni i Kosovës dhe kërkesat etike e të pavarësisë.</p></div>
    </div>
  </div>
</section>

<section class="section section--soft" id="karriera">
  <div class="wrap split split--rev">
    <div class="stack">
      <span class="eyebrow" data-reveal="up">Karriera</span>
      <h2 data-split>Doni të punoni me ne?</h2>
      <p class="lead" data-reveal="up">Aktualisht nuk kemi pozita të hapura, por pranojmë aplikime spontane nga kontabilistë dhe auditues që duan të rriten profesionalisht. Dërgoni CV-në tuaj dhe do t’ju kontaktojmë kur të hapet një pozitë.</p>
      <div data-reveal="up"><a class="btn btn--navy" href="mailto:{EMAIL}?subject=Aplikim%20p%C3%ABr%20pun%C3%AB">Dërgoni CV-në {ARROW}</a></div>
    </div>
    <div class="photo-stack" data-reveal="up" style="padding-bottom:0"><div class="main" style="aspect-ratio:4/3">{img("meeting", "Takim pune", "(max-width: 820px) 100vw, 50vw")}</div></div>
  </div>
</section>
<div style="height:clamp(72px,10vw,120px)"></div>
{cta("Le të njihemi personalisht.", "Ejani në zyrën tonë në Prishtinë ose bisedojmë online.")}
</main>
''' + footer()


def page_contact():
    hours = [("E hënë – E premte", "09:00 – 17:00", "1 2 3 4 5"), ("E shtunë", "Mbyllur", "6"), ("E diel", "Mbyllur", "0"), ("Festat zyrtare", "Mbyllur", "")]
    hrs = "".join(f'<li data-day="{d}"><span>{a}</span><span>{b}</span></li>' for a, b, d in hours)
    topics = "".join(f'<label><input type="checkbox" name="topic" value="{t}"><span>{t}</span></label>' for t in ["Auditim", "Kontabilitet", "Tatime", "Këshillim", "Tjetër"])
    items = "".join(f'<a class="c-item glass" href="{h}" data-reveal="left"><span class="icon icon--glass">{ic(i)}</span><span><small>{l}</small><b>{v}</b></span></a>' for i, l, v, h in [
        ("phone", "FARUK PREBEZA", PHONE, f"tel:{PHONE_RAW}"), ("phone", "BURIM SELMANI", PHONE2, f"tel:{PHONE2_RAW}"), ("mail", "EMAIL", EMAIL, f"mailto:{EMAIL}"), ("pin", "ADRESA", f"{STREET}, {CITY}", MAP_LINK)])
    return head("Kontakt · Na kontaktoni | Finova Prishtinë",
                f"Na kontaktoni për auditim, kontabilitet ose tatime. Telefon {PHONE}, email {EMAIL}, zyra në {STREET}, {CITY}. Përgjigje brenda 48 orëve të punës.",
                "kontakt.html", [faq_ld(FAQ_CONTACT), crumbs_ld([("Ballina", ""), ("Kontakt", "kontakt.html")])], page_type="ContactPage") + header("kontakt.html") + f'''
<main id="main">
<section class="hero hero--short">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap contact-grid">
    <div class="hero-copy">
      <nav class="crumbs intro" aria-label="Breadcrumb"><a href="index.html">Ballina</a><span aria-hidden="true">/</span><span aria-current="page">Kontakt</span></nav>
      <h1 class="intro" style="--d:.12s">Le të flasim<br>për <span class="accent underline">numrat.</span></h1>
      <p class="lead intro" style="--d:.25s">Na shkruani ose na telefononi. Ju kthejmë përgjigje brenda 48 orëve të punës.</p>
      <div class="c-list" data-stagger=".1">{items}</div>
    </div>
    <div class="intro-pop" style="--d:.35s">
      <!-- Mesazhet dërgohen përmes Formspree (formspree.io) te email-i i Finova-s -->
      <form id="contact-form" class="form" action="https://formspree.io/f/mdezabey" method="POST" data-endpoint="https://formspree.io/f/mdezabey" novalidate>
        <input type="hidden" name="_subject" value="Kërkesë e re nga uebfaqja finova-ks.com">
        <div><h2>Na dërgoni një mesazh</h2><p class="fine" style="margin-top:6px">Fushat me * janë të detyrueshme.</p></div>
        <fieldset class="topics"><legend>Për çfarë keni nevojë?</legend>{topics}</fieldset>
        <div class="fields">
          <label class="field">Emri dhe mbiemri *<input name="name" type="text" autocomplete="name" placeholder="Emri Mbiemri" required></label>
          <label class="field">Kompania<input name="company" type="text" autocomplete="organization" placeholder="Emri i biznesit"></label>
          <label class="field">Email *<input name="email" type="email" autocomplete="email" inputmode="email" placeholder="ju@kompania.com" required></label>
          <label class="field">Telefoni<input name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+383"></label>
          <label class="field full">Mesazhi *<textarea name="message" rows="4" placeholder="Na tregoni shkurt për biznesin tuaj dhe çfarë ju duhet." required></textarea></label>
        </div>
        <label class="hp" aria-hidden="true">Mos e plotësoni<input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>
        <p id="form-error" class="form-error" role="alert" hidden></p>
        <p class="fine">Të dhënat tuaja trajtohen me konfidencialitet të plotë. Shih <a href="privatesia.html">politikën e privatësisë</a>.</p>
        <button class="btn" type="submit">Dërgo mesazhin {ARROW}</button>
      </form>
      <div id="form-done" class="form form-done" hidden tabindex="-1" role="status">
        <span class="ok">{ic("check")}</span>
        <h2>Faleminderit!</h2>
        <p class="lead">Mesazhi u dërgua. Do t’ju kontaktojmë brenda 48 orëve të punës.</p>
        <button class="btn btn--ghost" type="button" data-action="reset">Dërgo një mesazh tjetër</button>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:20px">
  <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:24px">
    <div class="map" data-reveal="mask" style="grid-column:span 2;min-width:0">
      <button class="map-cover" type="button" data-src="{MAP_EMBED}" aria-label="Shfaq hartën interaktive">
        <svg class="grid-map" aria-hidden="true" preserveAspectRatio="xMidYMid slice" viewBox="0 0 800 420"><g stroke="#fff" stroke-width="14" fill="none" opacity=".85"><path d="M-20 120 L820 80"/><path d="M-20 300 L820 340"/><path d="M200 -20 L260 440"/><path d="M560 -20 L520 440"/></g><g stroke="#fff" stroke-width="5" fill="none" opacity=".6"><path d="M-20 210 L820 200"/><path d="M380 -20 L400 440"/><path d="M80 -20 L120 440"/><path d="M700 -20 L680 440"/></g><path d="M600 230 q60 -40 120 0 t120 0 v200 h-240z" fill="#27E39A" opacity=".18"/></svg>
        <span class="pin"><i></i><span class="glass-light">Kliko për hartën · Rr. “Tirana”, Hyrja F</span></span>
      </button>
    </div>
    <div class="card" data-reveal="right" style="display:flex;flex-direction:column;gap:16px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><h3 style="margin:0">Orari i punës</h3><span class="open-now"><i class="dot"></i><span>Hapur</span></span></div>
      <ul class="hours" data-hours>{hrs}</ul>
      <p class="muted" style="font-size:14px">{STREET} · {CITY} {ZIP}</p>
      <a class="btn btn--navy" href="{MAP_LINK}" target="_blank" rel="noopener">Merr udhëzimet {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section--soft">
  <div class="wrap" style="display:grid;gap:40px">
    <div class="head center"><span class="eyebrow" data-reveal="up">Para se të na shkruani</span><h2 data-split>Pyetje të shpeshta</h2></div>
    {faq_html(FAQ_CONTACT)}
  </div>
</section>
<div style="height:clamp(72px,10vw,120px)"></div>
{cta("Afatet tatimore po afrohen?", "Mos prisni deri në ditën e fundit. Na kontaktoni sot.")}
</main>
''' + footer()


def page_privacy():
    return head("Politika e privatësisë dhe kushtet | Finova",
                "Si i mbledh, përdor dhe mbron Finova të dhënat personale të vizitorëve dhe klientëve, sipas Ligjit nr. 06/L-082 për Mbrojtjen e të Dhënave Personale.",
                "privatesia.html", [crumbs_ld([("Ballina", ""), ("Privatësia", "privatesia.html")])]) + header("") + f'''
<main id="main">
<section class="hero hero--short" style="padding-bottom:140px">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap" style="grid-template-columns:1fr">
    <div class="hero-copy">
      <nav class="crumbs intro" aria-label="Breadcrumb"><a href="index.html">Ballina</a><span aria-hidden="true">/</span><span aria-current="page">Privatësia</span></nav>
      <h1 class="intro" style="--d:.12s">Politika e <span class="accent">privatësisë</span></h1>
      <p class="lead intro" style="--d:.25s">Përditësuar më: dhjetor 2026</p>
    </div>
  </div>
</section>
<section class="section" style="padding-top:20px">
  <!-- Teksti është model. Kërkoni rishikim ligjor para publikimit. -->
  <article class="prose" data-reveal="up">
    <p>{LEGAL_NAME} (“Finova”, “ne”) respekton privatësinë tuaj. Kjo politikë shpjegon cilat të dhëna mbledhim përmes kësaj uebfaqeje, pse i mbledhim dhe si i mbrojmë, në përputhje me Ligjin nr. 06/L-082 për Mbrojtjen e të Dhënave Personale në Republikën e Kosovës.</p>
    <h2>Çfarë të dhënash mbledhim</h2>
    <ul><li>Të dhënat që na i jepni vullnetarisht në formularin e kontaktit: emri, kompania, email-i, telefoni dhe mesazhi.</li>
        <li>Të dhëna teknike bazë (p.sh. lloji i shfletuesit), vetëm nëse aktivizohet një mjet statistikash që respekton privatësinë.</li></ul>
    <h2>Pse i përdorim</h2>
    <ul><li>Për t’iu përgjigjur kërkesës suaj dhe për t’ju dërguar ofertë.</li><li>Për të ofruar shërbimet e kontraktuara.</li><li>Për të përmbushur detyrimet ligjore (p.sh. ligjet tatimore dhe kundër pastrimit të parave).</li></ul>
    <h2>Sa kohë i ruajmë</h2>
    <p>Mesazhet nga formulari i ruajmë deri në 12 muaj nëse nuk bëheni klient. Dokumentet e klientëve ruhen sipas afateve të kërkuara me ligj.</p>
    <h2>Ndarja me palë të treta</h2>
    <p>Nuk i shesim dhe nuk i ndajmë të dhënat tuaja për marketing. Harta e Google ngarkohet vetëm kur ju klikoni mbi të.</p>
    <h2>Të drejtat tuaja</h2>
    <p>Keni të drejtë të kërkoni qasje, korrigjim ose fshirje të të dhënave tuaja, si dhe të paraqisni ankesë në Agjencinë për Informim dhe Privatësi. Na shkruani në <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <h2 id="kushtet">Kushtet e përdorimit</h2>
    <p>Përmbajtja e kësaj uebfaqeje ka karakter informues dhe nuk zëvendëson këshillën profesionale individuale. Çdo angazhim formalizohet me marrëveshje me shkrim. Të gjitha të drejtat mbi përmbajtjen dhe logon i takojnë {LEGAL_NAME}</p>
  </article>
</section>
</main>
''' + footer()


def page_404():
    return head("Faqja nuk u gjet | Finova", "Kjo faqe nuk ekziston. Kthehuni në ballinë të Finova.", "404.html", noindex=True) + header("") + f'''
<main id="main" class="hero nf" style="padding:0">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="stack" style="position:relative;align-items:center">
    <div class="big intro">404</div>
    <h1 class="intro" style="--d:.15s;font-size:clamp(28px,4vw,40px)">Ky bilanc nuk barazohet.</h1>
    <p class="lead intro" style="--d:.3s">Faqja që kërkoni nuk ekziston ose është zhvendosur.</p>
    <div class="hero-actions intro" style="--d:.45s;justify-content:center"><a class="btn" href="index.html">Kthehu në ballinë {ARROW}</a><a class="btn btn--ghost" href="kontakt.html">Na kontaktoni</a></div>
  </div>
</main>
</body></html>
'''

# ------------------------------------------------------------------ extras
def extras():
    pages = [("", "1.0", "weekly"), ("sherbimet.html", "0.9", "monthly"), ("rreth-nesh.html", "0.7", "monthly"),
             ("kontakt.html", "0.8", "monthly"), ("privatesia.html", "0.3", "yearly")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-10</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for p, pr, c in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"""# Finova
User-agent: *
Allow: /
Disallow: /tools/

# AI search & assistants are welcome (GEO)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")
    svc = "\n".join(f"- [{t}]({SITE}/sherbimet.html#{a}): {desc}" for a, t, _, im, sub, desc, tags, k in SERVICES)
    faqs = "\n".join(f"### {q}\n{a}\n" for q, a in FAQ_HOME + FAQ_SVC)
    team = "\n".join(f"- {n}: {r}. {q}." for n, r, q, *_ in TEAM)
    write("llms.txt", f"""# Finova

> Finova ({LEGAL_NAME}) është kompani auditimi, kontabiliteti dhe këshillimi tatimor me seli në {CITY}, Kosovë (themeluar më {FOUNDED}). Partnerët e auditimit janë auditorë ligjorë të licencuar nga Këshilli i Kosovës për Raportim Financiar (KKRF) dhe anëtarë të SCAAK dhe IKAF. Ekipi ka mbi {EXPERIENCE} vite përvojë dhe shërben {CLIENTS}+ biznese klientë.

Finova (FIN + NOVA) punon sipas SNA/ISA, ISRE, ISQM, SNRF/IFRS, SNK/IAS dhe SNRF për NVM, në përputhje me legjislacionin e Kosovës dhe kërkesat etike e të pavarësisë. Nuk publikon çmime: çdo ofertë është e personalizuar.

## Ekipi
{team}

## Industritë
Tregti, prodhim, ndërtim, shërbime, OJQ, institucione publike.

## Kontakt
- Adresa: {STREET}, {ZIP} {CITY}, Kosovë
- Telefoni: {PHONE} (Faruk Prebeza), {PHONE2} (Burim Selmani)
- Email: {EMAIL}
- Orari: E hënë–E premte 09:00–17:00; mbyllur në festat zyrtare
- Harta: {MAP_LINK}

## Shërbimet
{svc}

## Faqet
- [Ballina]({SITE}/)
- [Shërbimet]({SITE}/sherbimet.html)
- [Rreth nesh]({SITE}/rreth-nesh.html)
- [Kontakt]({SITE}/kontakt.html)

## Pyetje të shpeshta
{faqs}""")
    write("site.webmanifest", json.dumps({"name": "Finova · Auditim & Kontabilitet", "short_name": "Finova", "lang": "sq",
        "start_url": "./", "display": "standalone", "background_color": "#ffffff", "theme_color": "#ffffff",
        "icons": [{"src": "images/favicon.svg", "sizes": "any", "type": "image/svg+xml"},
                  {"src": "images/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    write("index.html", page_index())
    write("sherbimet.html", page_services())
    write("rreth-nesh.html", page_about())
    write("kontakt.html", page_contact())
    write("privatesia.html", page_privacy())
    write("404.html", page_404())
    extras()
