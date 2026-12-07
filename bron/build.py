#!/usr/bin/env python3
"""Bouwt de statische site van in2impact.nl.

Gebruik:  python3 bron/build.py   (vanuit de hoofdmap van de repo)

Alle teksten staan in bron/paginas.py. Dit script zet ze in de vaste
opmaak (kop, menu, footer, structured data) en schrijft per pagina een
map met index.html, plus sitemap.xml. Stijl: assets/site.css.
"""
import html
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SITE = "https://in2impact.nl"
ORG_ID = SITE + "/#organisatie"
MAIL = "in2impact@outlook.com"
TEL_AERIUS = ("06 20 59 53 39", "+31620595339")
TEL_MKI = ("06 83 90 45 17", "+31683904517")
ADRES = "Ried 10, 9285 KK Buitenpost"
KVK = "42128586"
VASTE_ZIN = ("In2Impact · Ingenieursbureau voor AERIUS en MKI in de infra · Vanuit Noord-Nederland "
             "voor heel Nederland · Ried 10, 9285 KK Buitenpost · KvK 42128586")

REGIO = ('\n        <p class="regio">Ingenieursbureau uit Noord-Nederland, gevestigd in Buitenpost. '
         'Zit u ergens anders in Nederland? Dan helpen we u ook graag.</p>')

LOGO_SVG = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 42 C6 18 20 6 44 4 C44 28 32 42 6 42Z" fill="#1f9d55"/>'
            '<path d="M10 38 L19 29 L24 32 L36 16" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M30 15 L36.5 15.5 L36 22" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')

NAV = [("aerius", "/aerius-berekening/", "AERIUS"),
       ("mki", "/mki-berekening/", "MKI"),
       ("kosten", "/kosten/", "Kosten")]


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def ld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, ensure_ascii=False, indent=1) + "\n</script>")


# ---------- structured data ----------

def org_ld():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": ORG_ID,
        "name": "In2Impact",
        "slogan": "Inzicht in impact",
        "description": ("Ingenieursbureau uit Buitenpost. Vanuit Noord-Nederland AERIUS-stikstofberekeningen en "
                        "MKI-berekeningen voor infraprojecten in heel Nederland: bruggen, kademuren, wegen, dijken en kabeltracés."),
        "url": SITE + "/",
        "logo": SITE + "/img/logo-mail-groot.png",
        "image": SITE + "/img/hero.jpg",
        "email": MAIL,
        "telephone": TEL_AERIUS[1],
        "contactPoint": [
            {"@type": "ContactPoint", "contactType": "AERIUS-berekeningen", "telephone": TEL_AERIUS[1],
             "email": MAIL, "areaServed": "NL", "availableLanguage": "nl"},
            {"@type": "ContactPoint", "contactType": "MKI-berekeningen", "telephone": TEL_MKI[1],
             "email": MAIL, "areaServed": "NL", "availableLanguage": "nl"},
        ],
        "address": {"@type": "PostalAddress", "streetAddress": "Ried 10", "postalCode": "9285 KK",
                    "addressLocality": "Buitenpost", "addressRegion": "Friesland", "addressCountry": "NL"},
        "areaServed": [
            {"@type": "AdministrativeArea", "name": "Friesland"},
            {"@type": "AdministrativeArea", "name": "Groningen"},
            {"@type": "AdministrativeArea", "name": "Drenthe"},
            {"@type": "Country", "name": "Nederland"},
        ],
        "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": KVK},
        "knowsAbout": ["AERIUS Calculator", "stikstofdepositie", "natuurvergunning", "Natura 2000",
                       "Milieukostenindicator (MKI)", "DuboCalc", "Nationale Milieudatabase",
                       "Bepalingsmethode Milieuprestatie Bouwwerken", "grond-, weg- en waterbouw (GWW)",
                       "bruggen", "kademuren", "dijkversterking", "kabeltracés"],
        "knowsLanguage": "nl",
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Diensten",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "AERIUS-berekening", "url": SITE + "/aerius-berekening/"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "MKI-berekening", "url": SITE + "/mki-berekening/"}},
            ]},
    }


def service_ld(p):
    s = p["service"]
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": SITE + p["path"] + "#dienst",
        "name": s["name"],
        "serviceType": s.get("type", s["name"]),
        "description": p["desc"],
        "url": SITE + p["path"],
        "provider": {"@id": ORG_ID},
        "areaServed": {"@type": "Country", "name": "Nederland"},
        "audience": {"@type": "BusinessAudience",
                     "audienceType": s.get("audience", "Aannemers, ingenieursbureaus, gemeenten, provincies, waterschappen en Rijkswaterstaat")},
    }


def faq_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in items],
    }


def crumbs_ld(crumbs):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                            for i, (n, u) in enumerate(crumbs)],
    }


# ---------- bouwstenen ----------

def page_hero(crumbs, kicker, h1, lead, img=None, alt="", regio=False):
    trail = " / ".join([f'<a href="{u}">{esc(n)}</a>' for n, u in crumbs[:-1]] + [esc(crumbs[-1][0])])
    fig = (f'<figure><img src="{img}" alt="{esc(alt)}" width="1400" height="840"></figure>' if img else "")
    return f'''<section class="page-hero{'' if img else ' solo'}">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Kruimelpad">{trail}</nav>
        <p class="kicker" style="margin-top:18px">{esc(kicker)}</p>
        <h1>{esc(h1)}</h1>
        <span class="rule"></span>
        <p class="answer">{lead}</p>{REGIO if regio else ""}
      </div>
      {fig}
    </div>
  </section>'''


def faq_section(title, items, alt=False):
    det = "\n".join(f"        <details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in items)
    return f'''<section class="block{' alt' if alt else ''}" aria-labelledby="faq-titel">
    <div class="wrap faq-wrap">
      <div><p class="kicker">Veelgestelde vragen</p><h2 id="faq-titel" style="margin-top:12px">{esc(title)}</h2></div>
      <div class="faq">
{det}
      </div>
    </div>
  </section>'''


def cta(dienst="", tekst=None):
    tel = TEL_AERIUS if dienst == "aerius" else TEL_MKI
    label = {"aerius": "AERIUS", "mki": "MKI"}.get(dienst)
    q = f"?dienst={dienst}" if dienst else ""
    tel_html = (f'<p>Liever even bellen over uw {label}-berekening? '
                f'<a class="tel" href="tel:{tel[1]}">{tel[0]}</a></p>') if label else \
               (f'<p>Bel voor AERIUS <a class="tel" href="tel:{TEL_AERIUS[1]}">{TEL_AERIUS[0]}</a>, '
                f'voor MKI <a class="tel" href="tel:{TEL_MKI[1]}">{TEL_MKI[0]}</a>.</p>')
    tekst = tekst or ("Beschrijf kort uw project. Binnen één werkdag hoort u wat de mogelijkheden, de doorlooptijd en de prijs zijn. "
                      "Vanuit Buitenpost werken we voor projecten in heel Nederland.")
    return f'''<section class="cta-band" aria-labelledby="cta-titel">
    <div class="wrap">
      <div>
        <h2 id="cta-titel">Offerte aanvragen</h2>
        <p>{tekst}</p>
        {tel_html}
      </div>
      <div class="actions">
        <a class="btn btn-white" href="/contact/{q}">Vraag een offerte aan</a>
        <a class="btn btn-line" href="/kosten/">Bekijk de kosten</a>
      </div>
    </div>
  </section>'''


def related(links):
    return '<div class="related">' + "".join(f'<a href="{u}">{esc(n)}</a>' for n, u in links) + "</div>"


def header(active):
    cur_attr = ' aria-current="page"'
    items = "".join(
        f'<li><a href="{u}"{cur_attr if k == active else ""}>{n}</a></li>' for k, u, n in NAV)
    cur = ' aria-current="page"' if active == "contact" else ""
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="In2Impact, naar de homepage">
      {LOGO_SVG}
      <span class="wordmark">in<b>2</b>impact<small>Inzicht in impact</small></span>
    </a>
    <nav aria-label="Hoofdmenu">
      <ul>
        {items}
        <li><a href="/contact/" class="nav-cta"{cur}>Contact</a></li>
      </ul>
    </nav>
  </div>
</header>'''


def footer():
    return f'''<footer>
  <div class="wrap cols">
    <div>
      <h3>In2Impact</h3>
      <p>Ingenieursbureau voor AERIUS- en MKI-berekeningen in de infra. Vanuit Noord-Nederland voor heel Nederland.</p>
      <p>{ADRES}<br>KvK {KVK}</p>
    </div>
    <div>
      <h3>Diensten</h3>
      <ul>
        <li><a href="/aerius-berekening/">AERIUS-berekening</a></li>
        <li><a href="/mki-berekening/">MKI-berekening</a></li>
        <li><a href="/kosten/">Kosten</a></li>
        <li><a href="/contact/">Offerte aanvragen</a></li>
      </ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        <li>AERIUS: <a href="tel:{TEL_AERIUS[1]}">{TEL_AERIUS[0]}</a></li>
        <li>MKI: <a href="tel:{TEL_MKI[1]}">{TEL_MKI[0]}</a></li>
        <li><a href="/privacy/">Privacyverklaring</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap legal">{VASTE_ZIN}</div>
</footer>'''


def render(p):
    url = SITE + p["path"]
    img = SITE + p.get("og", "/img/hero.jpg")
    blocks = list(p.get("ld", []))
    if p.get("service"):
        blocks.append(service_ld(p))
    if p.get("faq"):
        blocks.append(faq_ld(p["faq"]))
    if p.get("crumbs") and len(p["crumbs"]) > 1:
        blocks.append(crumbs_ld(p["crumbs"]))
    robots = '<meta name="robots" content="noindex">\n' if p.get("noindex") else ""
    scripts = "".join(f'\n<script src="{s}" defer></script>' for s in p.get("scripts", []))
    canonical = "" if p.get("noindex") else f'<link rel="canonical" href="{url}">\n'
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
{robots}{canonical}<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/mulish-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="In2Impact">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
{chr(10).join(ld(b) for b in blocks)}
</head>
<body>
{header(p.get("nav"))}

<main>
{p["body"]}
</main>

{footer()}{scripts}
</body>
</html>
'''


def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    if path.endswith("/"):
        full = os.path.join(full, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    from paginas import PAGINAS
    today = date.today().isoformat()
    urls = []
    for p in PAGINAS:
        out = p.get("file", p["path"])
        write(out, render(p))
        if not p.get("noindex"):
            urls.append(p["path"])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>")
    sm.append("</urlset>")
    write("/sitemap.xml", "\n".join(sm) + "\n")
    print(f"{len(PAGINAS)} pagina's gebouwd, {len(urls)} in sitemap.xml")


if __name__ == "__main__":
    main()
