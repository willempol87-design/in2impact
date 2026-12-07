"""Alle teksten van in2impact.nl, per pagina.

Elke pagina is een dict met:
  path   URL van de pagina (eindigt op /)
  title  <title> (uniek per pagina)
  desc   meta description (uniek per pagina)
  nav    welk menu-item actief is
  crumbs kruimelpad [(naam, url), ...]
  faq    [(vraag, antwoord-html), ...]  -> zichtbaar op de pagina en als FAQPage-JSON-LD
  service {"name": ...}                 -> Service-JSON-LD met provider In2Impact
  body   de HTML van de pagina

Prijzen die nog ingevuld moeten worden staan in PRIJZEN hieronder.
"""
from build import page_hero, faq_section, cta, related, esc, org_ld, MAIL, TEL_AERIUS, TEL_MKI, ADRES, KVK

# ------------------------------------------------------------------
# PRIJZEN: bandbreedtes (laag, hoog) in euro's excl. btw. Zolang een waarde
# None is, staat er een gele placeholder op de site.
# ------------------------------------------------------------------
PRIJZEN = {
    "aerius_een_fase": (400, 900),      # AERIUS, één fase (alleen bouw- of alleen gebruiksfase), overzichtelijk project
    "aerius_bouw_gebruik": (700, 1800),  # AERIUS, bouw- én gebruiksfase, bijv. woningbouwplan
    "aerius_agrarisch": (800, 2000),     # AERIUS agrarisch bedrijf / stal
    "aerius_infra": (900, 2500),         # AERIUS infra/GWW bouwfase, lijnvormig of meerdere werkvakken
    "mki_basis": (900, 2500),            # MKI-berekening één ontwerp
    "mki_tender": (2000, 6000),           # MKI voor een tender, inclusief varianten en onderbouwing
    "mpg_woning": (350, 900),           # MPG woning / klein woningbouwproject
    "mpg_utiliteit": (1000, 3500),        # MPG kantoor of utiliteitsgebouw
    "uurtarief": 100,            # uurtarief voor meerwerk, vragen bevoegd gezag e.d.
}


def euro(v):
    return f"€ {v:,}".replace(",", ".")


def prijs(key):
    """Bandbreedte (laag, hoog) of één bedrag, als tekst. None = gele placeholder."""
    v = PRIJZEN.get(key)
    if v is None:
        return '<span class="todo">€ [prijs invullen]</span>'
    if isinstance(v, tuple):
        return f"{euro(v[0])} tot {euro(v[1])}"
    return euro(v)


ARROW = '<span aria-hidden="true">→</span>'


def cards(items):
    lis = "".join(
        f'<li><a href="{u}"><strong>{esc(t)}</strong><span>{d}</span><span class="go">Lees meer {ARROW}</span></a></li>'
        for t, u, d in items)
    return f'<ul class="cards">{lis}</ul>'


def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><h3>{esc(h)}</h3><p>{t}</p></li>" for h, t in items) + "</ol>"


def section(inner, alt=False, label=None):
    lab = f' aria-labelledby="{label}"' if label else ""
    return f'<section class="block{" alt" if alt else ""}"{lab}>\n    <div class="wrap">\n{inner}\n    </div>\n  </section>'


def two_col(left, right):
    return f'<section class="block">\n    <div class="wrap two-col">\n      <div>{left}</div>\n      <div>{right}</div>\n    </div>\n  </section>'


def head(kicker, title, intro=None, hid=None):
    i = f' id="{hid}"' if hid else ""
    p = f"<p>{intro}</p>" if intro else ""
    return f'<div class="sec-head"><p class="kicker">{esc(kicker)}</p><h2{i}>{esc(title)}</h2>{p}</div>'


AERIUS_SECTOREN = [
    ("Woningbouw", "/aerius-berekening/woningbouw/", "Bouw- en gebruiksfase van een woningbouwplan of omgevingsplanwijziging."),
    ("Agrarisch", "/aerius-berekening/agrarisch/", "Stallen, uitbreidingen en wijzigingen op agrarische bedrijven."),
    ("Zonnepark en windpark", "/aerius-berekening/zonnepark-windpark/", "Aanleg van zonneparken, windparken en kabeltracés."),
    ("Infra en bouwfase", "/aerius-berekening/infra-bouwfase/", "Bouwmaterieel en bouwverkeer bij wegen, bruggen, kades en dijken."),
]
MKI_SECTOREN = [
    ("Aanbesteding", "/mki-berekening/aanbesteding/", "De MKI verlagen en onderbouwen voor uw inschrijving."),
    ("Wegen en fietspaden", "/mki-berekening/wegen-fietspaden/", "Asfalt, beton, fundering en onderhoud van verhardingen."),
    ("Bruggen en viaducten", "/mki-berekening/bruggen-viaducten/", "Staal, beton of hout: varianten eerlijk vergeleken."),
    ("Kademuren en dijken", "/mki-berekening/kademuren-dijken/", "Damwanden, deksloven, oevers en dijkversterkingen."),
]

PAGINAS = []

# ==================================================================
# HOME
# ==================================================================
HOME_FAQ = [
    ("Wat doet In2Impact?",
     "In2Impact is een ingenieursbureau uit Buitenpost. Vanuit Noord-Nederland maken we AERIUS-stikstofberekeningen, "
     "MKI-berekeningen en MPG-berekeningen voor projecten in heel Nederland, met advies over wat de uitkomst betekent voor "
     "uw vergunning of inschrijving."),
    ("Werken jullie alleen in Noord-Nederland?",
     "Nee. Onze thuisbasis is Buitenpost, maar de berekeningen zijn bureauwerk. We werken voor projecten in heel Nederland, "
     "van Groningen tot Brabant."),
    ("Wat is het verschil tussen een AERIUS-, MKI- en MPG-berekening?",
     'Een <a href="/aerius-berekening/">AERIUS-berekening</a> gaat over stikstof die neerslaat op beschermde natuur. '
     'Een <a href="/mki-berekening/">MKI-berekening</a> drukt de milieu-impact van een ontwerp uit in euro\'s, vooral in de '
     'grond-, weg- en waterbouw. Een <a href="/mpg-berekening/">MPG-berekening</a> is de milieuprestatie van een gebouw, '
     "verplicht bij nieuwbouw van onder meer woningen en kantoren."),
    ("Wat kost een berekening?",
     'Dat hangt af van de omvang van het project. Op de pagina <a href="/kosten/">kosten</a> staan prijsindicaties per soort '
     "berekening. Na een korte intake krijgt u altijd een offerte op maat met een vaste prijs."),
    ("Hoe snel kunnen jullie beginnen?",
     "U krijgt binnen één werkdag een reactie. Een overzichtelijke berekening is vaak binnen enkele werkdagen klaar, "
     "zodra de gegevens compleet zijn."),
]

home_body = f'''<section class="hero" aria-labelledby="slogan">
    <img class="hero-art" src="/img/hero.jpg" alt="Zonnepanelen in een zonnepark op een grasveld onder een blauwe lucht met wolken" width="2000" height="1331" fetchpriority="high">
    <div class="wrap">
      <p class="kicker">Ingenieursbureau uit het Noorden</p>
      <h1 id="slogan">Inzicht in impact.</h1>
      <p class="hero-lead">AERIUS-, MKI- en MPG-berekeningen voor projecten in heel Nederland. Met helder advies bij de uitkomst en hulp in het contact met de vergunningverlener.</p>
      <div class="hero-actions">
        <a class="btn btn-green" href="/aerius-berekening/">AERIUS-berekening</a>
        <a class="btn btn-line" href="/mki-berekening/">MKI-berekening</a>
        <a class="btn btn-line" href="/mpg-berekening/">MPG-berekening</a>
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="waarom">
    <div class="wrap center">
      <div class="intro">
        <p class="kicker">Waarom bij ons</p>
        <h2 id="waarom">Een team dat weet wat er gevraagd wordt</h2>
        <span class="rule"></span>
        <p>In2Impact is een ingenieursbureau uit Buitenpost. Vanuit Noord-Nederland maken we AERIUS-stikstofberekeningen, MKI-berekeningen en MPG-berekeningen voor projecten in heel Nederland. We werkten eerder bij ingenieursbureaus, aannemers en overheden, en weten wat een vergunningverlener of aanbestedende dienst verwacht.</p>
        <p>We hebben uiteenlopende ontwerptrajecten en tenders van dichtbij meegemaakt. Die ervaring vertalen we naar meer dan alleen een berekening: helder en praktisch advies over wat de resultaten betekenen, welke kansen er liggen en wat de vervolgstappen zijn richting vergunning of gunning. Met korte lijnen en snelle doorlooptijden.</p>
      </div>
      <div class="usp">
        <div>
          <svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="17" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M22 12v10l7 5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
          <h3>Snel resultaat</h3>
          <p>Korte doorlooptijden, zodat uw aanvraag of inschrijving niet stilvalt.</p>
        </div>
        <div>
          <svg viewBox="0 0 44 44" aria-hidden="true"><path d="M8 32l9-9 6 6 13-14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M28 15h8v8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <h3>Meer dan een berekening</h3>
          <p>Door onze ervaring in ontwerp en tenders krijgt u een advies waar u echt iets mee kunt.</p>
        </div>
        <div>
          <svg viewBox="0 0 44 44" aria-hidden="true"><path d="M8 11h28v17H20l-8 6v-6H8z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><path d="M15 18h14M15 23h9" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
          <h3>Samen richting vergunning</h3>
          <p>Vragen van gemeente, provincie of omgevingsdienst pakken we samen met u op.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="feature" aria-labelledby="f-aerius">
    <div class="copy">
      <p class="kicker">Stikstof</p>
      <h2 id="f-aerius">AERIUS-berekening</h2>
      <span class="rule"></span>
      <p>Bouwt of verbouwt u in de buurt van beschermde natuur? Met AERIUS Calculator berekenen we hoeveel stikstof uw project op die natuur laat neerslaan, voor de bouwfase en de gebruiksfase. Zo weet u of een natuurvergunning nodig is, en hoe u die onderbouwt.</p>
      <a class="more" href="/aerius-berekening/">Meer over de AERIUS-berekening {ARROW}</a>
    </div>
    <figure><img src="/img/aerius.jpg" alt="Bospad door een hoog naaldbos met zonlicht tussen de bomen" width="1400" height="932" loading="lazy"></figure>
  </section>

  <section class="feature flip" aria-labelledby="f-mki">
    <div class="copy">
      <p class="kicker">Milieukosten</p>
      <h2 id="f-mki">MKI-berekening</h2>
      <span class="rule"></span>
      <p>Met een MKI-berekening ziet u hoe groot de milieu-impact van uw ontwerp is, uitgedrukt in euro's. Hoe lager het bedrag, hoe duurzamer het ontwerp. Opdrachtgevers als Rijkswaterstaat en gemeenten wegen de MKI steeds vaker mee in aanbestedingen, dus een lage MKI helpt u de opdracht te winnen.</p>
      <a class="more" href="/mki-berekening/">Meer over de MKI-berekening {ARROW}</a>
    </div>
    <figure><img src="/img/mki.jpg" alt="Ingenieur tekent met potlood en liniaal aan een constructietekening op een bureau" width="1400" height="788" loading="lazy"></figure>
  </section>

  <section class="feature" aria-labelledby="f-mpg">
    <div class="copy">
      <p class="kicker">Gebouwen</p>
      <h2 id="f-mpg">MPG-berekening</h2>
      <span class="rule"></span>
      <p>Voor nieuwe woningen, kantoren en sinds 1 juli 2026 ook voor onder meer scholen, winkels en bedrijfshallen is een MPG-berekening nodig bij de vergunning of bouwmelding. We maken de berekening en laten zien met welke materiaalkeuzes u ruim onder de eis blijft.</p>
      <a class="more" href="/mpg-berekening/">Meer over de MPG-berekening {ARROW}</a>
    </div>
    <figure><img src="/img/gww.jpg" alt="Grachtenpanden en een kademuur langs een gracht in de avondschemering" width="1400" height="933" loading="lazy"></figure>
  </section>

  <section class="block alt" aria-labelledby="projecten">
    <div class="wrap center">
      <div class="intro">
        <p class="kicker">Projecten</p>
        <h2 id="projecten">Van kademuur tot zonnepark</h2>
        <span class="rule"></span>
        <p>We rekenen voor projecten in de grond-, weg- en waterbouw, de energietransitie, de agrarische sector en de bouw. Kies uw type project voor wat er bij dat soort werk speelt.</p>
      </div>
      <ul class="tags">
        <li><a href="/mki-berekening/kademuren-dijken/">Kademuren en dijken</a></li>
        <li><a href="/mki-berekening/bruggen-viaducten/">Bruggen en viaducten</a></li>
        <li><a href="/mki-berekening/wegen-fietspaden/">Wegen en fietspaden</a></li>
        <li><a href="/mki-berekening/aanbesteding/">MKI in aanbestedingen</a></li>
        <li><a href="/aerius-berekening/infra-bouwfase/">Stikstof in de bouwfase</a></li>
        <li><a href="/aerius-berekening/zonnepark-windpark/">Zonne- en windparken</a></li>
        <li><a href="/aerius-berekening/woningbouw/">Woningbouw</a></li>
        <li><a href="/aerius-berekening/agrarisch/">Agrarische bedrijven</a></li>
      </ul>
    </div>
  </section>

  {faq_section("Vragen over In2Impact", HOME_FAQ)}

  {cta()}

<script>
/* Oude links (in2impact.nl/#aerius) doorsturen naar de nieuwe pagina's */
(function(){{var m={{'#aerius':'/aerius-berekening/','#mki':'/mki-berekening/','#contact':'/contact/','#mpg':'/mpg-berekening/'}};if(m[location.hash])location.replace(m[location.hash]);}})();
</script>'''

PAGINAS.append(dict(
    path="/", nav=None,
    title="AERIUS-, MKI- en MPG-berekeningen | In2Impact",
    desc="Ingenieursbureau uit Buitenpost. Vanuit Noord-Nederland AERIUS-, MKI- en MPG-berekeningen voor projecten in heel Nederland. Vaste prijs na intake.",
    ld=[org_ld()], faq=HOME_FAQ, body=home_body))

# ==================================================================
# AERIUS
# ==================================================================
AERIUS_FAQ = [
    ("Wanneer heb ik een AERIUS-berekening nodig?",
     "Zodra uw project stikstof uitstoot in de buurt van beschermde natuur, bijvoorbeeld door bouwmaterieel, extra verkeer, "
     "stallen of een stookinstallatie. Gemeente, provincie of omgevingsdienst vraagt dan meestal om een berekening als onderbouwing."),
    ("Wat is het verschil tussen de bouwfase en de gebruiksfase?",
     "De bouwfase gaat over de tijdelijke uitstoot tijdens de aanleg: graafmachines, kranen, heistellingen en vrachtverkeer. "
     "De gebruiksfase gaat over de blijvende uitstoot daarna, zoals verkeer van bewoners of bezoekers, stallen en installaties. "
     "Meestal moeten beide fases worden berekend."),
    ("Wat gebeurt er als de berekening een toename laat zien?",
     "Dan is in de regel een omgevingsvergunning voor een Natura 2000-activiteit nodig. We kijken eerst samen naar maatregelen "
     "die de depositie verlagen, zoals elektrisch of emissiearm materieel, minder transportbewegingen of een andere fasering. "
     "Blijft er een toename over, dan onderbouwen we de aanvraag."),
    ("Is een stikstofonderzoek hetzelfde als een AERIUS-berekening?",
     "Meestal wel. Met een stikstofonderzoek of stikstofberekening wordt vrijwel altijd een berekening met AERIUS Calculator bedoeld, "
     "met een toelichting op de uitgangspunten en de uitkomst. Die toelichting leveren we standaard mee."),
    ("Wat kost een AERIUS-berekening?",
     f"Meestal {prijs('aerius_een_fase')} excl. btw voor één fase en {prijs('aerius_bouw_gebruik')} voor bouw- én gebruiksfase. "
     'Het hangt af van de omvang van het project en het aantal bronnen. Zie de pagina <a href="/kosten/">kosten</a>. '
     "Na een korte intake ontvangt u een offerte op maat met een vaste prijs."),
    ("Hoe lang duurt een AERIUS-berekening?",
     "Voor een overzichtelijk project heeft u vaak binnen enkele werkdagen een rapport, zodra alle gegevens compleet zijn."),
    ("Met welke versie van AERIUS rekenen jullie?",
     "Altijd met de versie van AERIUS Calculator die op dat moment voorgeschreven is. Verschijnt er een nieuwe versie terwijl "
     "uw aanvraag loopt, dan laten we weten of opnieuw rekenen nodig is."),
    ("Helpen jullie ook als de vergunningverlener vragen stelt?",
     "Ja. We lichten de berekening toe, passen hem aan waar nodig en denken mee over maatregelen om de depositie te verlagen."),
]

aerius_body = f'''{page_hero([("Home", "/"), ("AERIUS-berekening", "/aerius-berekening/")], "Stikstof", "AERIUS-berekening laten maken",
    "Een AERIUS-berekening laat zien hoeveel stikstof uw project neerslaat op Natura 2000-gebieden. In2Impact maakt die berekening met AERIUS Calculator, voor de bouwfase en de gebruiksfase, en vertelt u wat de uitkomst betekent voor uw natuurvergunning. Voor een overzichtelijk project heeft u het rapport meestal binnen enkele werkdagen nadat de gegevens compleet zijn.",
    "/img/aerius.jpg", "Bospad door een hoog naaldbos met zonlicht tussen de bomen")}

  {two_col(
    head("Wat het is", "Wat een AERIUS-berekening laat zien") +
    "<p>AERIUS Calculator is het rekenprogramma dat de overheid voorschrijft om stikstofdepositie te bepalen. We brengen alle bronnen van uw project in beeld, zoals bouwmaterieel, transport, verwarming of stallen, en berekenen de depositie in mol per hectare per jaar op stikstofgevoelige natuur.</p>"
    "<p>Blijkt er een toename van depositie op stikstofgevoelige natuur, dan is in de regel een omgevingsvergunning voor een Natura 2000-activiteit nodig. Is er geen toename, dan onderbouwt de berekening juist dat dit niet nodig is.</p>",
    head("Wanneer nodig", "Voor welke projecten") + checklist([
        "<strong>Bruggen, kademuren en oevers</strong>, zoals vervanging van een kademuur of de bouw van een brug of viaduct.",
        "<strong>Wegen, dijken en waterwerken</strong>, van reconstructie van een weg tot dijkversterking.",
        "<strong>Energietransitie</strong>, zoals zonneparken, windparken, kabeltracés en netuitbreidingen.",
        "<strong>Woningbouw en utiliteitsbouw</strong>, bij een omgevingsplanwijziging en de omgevingsvergunning.",
        "<strong>Agrarische en industriële bedrijven</strong>, bij uitbreiding of wijziging van activiteiten.",
    ]))}

  {section(head("Per sector", "AERIUS-berekening voor uw type project", "Elk soort project heeft zijn eigen bronnen en valkuilen. Lees wat er bij uw project meetelt.") + cards(AERIUS_SECTOREN), alt=True)}

  {two_col(
    head("Natuurvergunning", "Natuurvergunning aanvragen") +
    "<p>Laat de berekening een toename zien, dan vraagt u een omgevingsvergunning aan voor een Natura 2000-activiteit. Meestal is de provincie het bevoegd gezag. De AERIUS-berekening is de basis van die aanvraag, vaak aangevuld met een ecologische beoordeling van de gevolgen voor de natuur.</p>"
    "<p>De regels rond stikstof veranderen geregeld, bijvoorbeeld rond intern salderen en een mogelijke rekenkundige ondergrens. We houden die ontwikkelingen bij en vertellen u wat ze voor uw project betekenen.</p>",
    head("Aanleveren", "Welke gegevens we nodig hebben") + checklist([
        "<strong>Locatie en planning</strong>: tekening of kaart van het plangebied en de fasering van het werk.",
        "<strong>Materieel</strong>: welke machines, hoeveel uur ze draaien en hoe oud ze zijn of welke emissieklasse ze hebben.",
        "<strong>Transport</strong>: aantal vrachtwagens, bestelbussen en eventueel schepen, en hun route.",
        "<strong>Gebruiksfase</strong>: verkeer van gebruikers, installaties en eventuele stallen of andere bronnen.",
    ]) + "<p>Ontbreekt er iets? Dan maken we samen een onderbouwde aanname.</p>")}

  {section(head("Werkwijze", "Van gegevens tot vergunning") + steps([
        ("Intake", "We bespreken uw project, de planning en de gegevens die nodig zijn, zoals materieelinzet en verkeersbewegingen."),
        ("Berekening", "We modelleren de bronnen in AERIUS Calculator, apart voor de bouwfase en de gebruiksfase."),
        ("Rapport en advies", "U ontvangt een rekenrapport met toelichting en advies over maatregelen, zoals emissiearm of elektrisch materieel en fasering."),
        ("Vergunning", "We ondersteunen bij de aanvraag en beantwoorden samen met u de vragen van het bevoegd gezag."),
    ]) + '<p class="note">U ontvangt het officiële AERIUS-rekenrapport dat u direct kunt indienen, plus een korte notitie in gewone taal met wat de uitkomst voor uw project betekent.</p>', alt=True)}

  {faq_section("Vragen over de AERIUS-berekening", AERIUS_FAQ)}

  {cta("aerius")}'''

PAGINAS.append(dict(
    path="/aerius-berekening/", nav="aerius", og="/img/aerius.jpg",
    crumbs=[("Home", "/"), ("AERIUS-berekening", "/aerius-berekening/")],
    title="AERIUS-berekening laten maken | In2Impact",
    desc="Stikstofdepositie van uw project berekend met AERIUS Calculator, voor bouw- en gebruiksfase. Inclusief advies richting natuurvergunning.",
    service={"name": "AERIUS-berekening", "type": "Stikstofdepositieberekening met AERIUS Calculator"},
    faq=AERIUS_FAQ, body=aerius_body))


def sector_page(parent, parent_path, parent_label, slug, kicker, h1, title, desc, lead, img, alt, sections, faq, dienst, links, service_name, faq_title=None):
    path = f"{parent_path}{slug}/"
    crumbs = [("Home", "/"), (parent_label, parent_path), (kicker, path)]
    body = (page_hero(crumbs, parent_label, h1, lead, img, alt) + "\n\n  " +
            "\n\n  ".join(sections) + "\n\n  " +
            faq_section(faq_title or f"Vragen over {h1 if h1[:2].isupper() else h1[0].lower() + h1[1:]}", faq) + "\n\n  " +
            section(head("Verder lezen", "Meer over dit onderwerp") + related(links), alt=True) + "\n\n  " +
            cta(dienst))
    PAGINAS.append(dict(path=path, nav=parent, og=img, crumbs=crumbs, title=title, desc=desc,
                        service={"name": service_name}, faq=faq, body=body))


# ---------- AERIUS: woningbouw ----------
sector_page("aerius", "/aerius-berekening/", "AERIUS-berekening", "woningbouw", "Woningbouw",
    "AERIUS-berekening voor woningbouw",
    "AERIUS-berekening woningbouw | In2Impact",
    "Stikstofberekening voor een woningbouwplan of omgevingsplanwijziging. Bouwfase en gebruiksfase, met advies over maatregelen.",
    "Voor vrijwel elk woningbouwplan vraagt de gemeente een AERIUS-berekening, voor zowel de bouwfase als de gebruiksfase. In2Impact berekent de stikstofdepositie van het bouwen en van het verkeer van de toekomstige bewoners, en laat zien of een natuurvergunning nodig is. Zo loopt uw omgevingsplanwijziging of vergunningaanvraag niet vast op stikstof.",
    "/img/gww.jpg", "Grachtenpanden en een kademuur langs een gracht in de avondschemering",
    [
        two_col(
            head("Bouwfase", "Wat telt mee tijdens het bouwen") + checklist([
                "<strong>Sloop en bouwrijp maken</strong>: graafmachines, shovels en afvoer van puin en grond.",
                "<strong>Fundering</strong>: heistellingen of schroefpaalmachines, vaak de grootste bron.",
                "<strong>Ruwbouw</strong>: bouwkranen, betonmixers, betonpompen en aanvoer van prefab-elementen.",
                "<strong>Bouwverkeer</strong>: vrachtwagens en bestelbussen van en naar de bouwplaats.",
            ]),
            head("Gebruiksfase", "Wat telt mee als er gewoond wordt") +
            "<p>Nieuwe woningen zijn gasloos, dus de uitstoot in de gebruiksfase komt vooral van verkeer: bewoners, bezoekers en bevoorrading. We bepalen de verkeersgeneratie met de gangbare CROW-kencijfers en rekenen het verkeer door tot het opgaat in het heersende verkeersbeeld.</p>"
            "<p>Bij grotere plannen nemen we ook voorzieningen mee, zoals een supermarkt, school of parkeergarage in het plan.</p>"),
        section(head("Valkuilen", "Waar woningbouwberekeningen vaak op stranden") + checklist([
                "<strong>Te optimistische draaiuren</strong>: een vergunningverlener vraagt door als de inzet van materieel niet past bij de omvang van het plan.",
                "<strong>Fasering vergeten</strong>: bouwt u in fases over meerdere jaren, dan moet dat in de berekening terugkomen.",
                "<strong>Verkeer te kort afgekapt</strong>: verkeer stopt niet bij de plangrens. Een te kleine wegenset levert vragen op.",
                "<strong>Kansen laten liggen</strong>: elektrisch materieel of prefab bouwen kan de bouwfase flink verlagen. Dat rekenen we vooraf door.",
            ]), alt=True),
    ],
    [
        ("Moet ik voor een klein woningbouwplan ook een AERIUS-berekening maken?",
         "Vaak wel. Ook bij een paar woningen vraagt de gemeente meestal om een berekening, omdat zonder berekening niet is aangetoond dat er geen stikstof neerslaat op beschermde natuur. Bij een klein plan is de berekening wel eenvoudiger en dus goedkoper."),
        ("Wie vraagt om de berekening?",
         "Meestal de gemeente, bij een omgevingsplanwijziging of de omgevingsvergunning voor het bouwen. Is er een toename, dan beoordeelt de provincie de natuurvergunning."),
        ("Welke gegevens heb ik nodig voor de bouwfase?",
         "Een bouwplanning en een inschatting van het materieel en de transportbewegingen. Heeft de aannemer nog geen planning, dan werken we met onderbouwde kentallen voor dit soort projecten."),
        ("Hoe verlaag ik de stikstofdepositie van de bouw?",
         "De grootste winst zit meestal in elektrisch of emissiearm materieel, minder transportbewegingen door prefab bouwen en het slim faseren van het werk. We rekenen de varianten voor u door."),
        ("Telt de gebruiksfase mee als de woningen gasloos zijn?",
         "Ja, want het verkeer van bewoners en bezoekers stoot stikstof uit. Bij gasloze woningen is verkeer meestal de enige bron in de gebruiksfase."),
    ],
    "aerius",
    [("AERIUS-berekening", "/aerius-berekening/"), ("Stikstof in de bouwfase", "/aerius-berekening/infra-bouwfase/"),
     ("MPG-berekening voor de woningen", "/mpg-berekening/"), ("Kosten", "/kosten/")],
    "AERIUS-berekening woningbouw")

# ---------- AERIUS: agrarisch ----------
sector_page("aerius", "/aerius-berekening/", "AERIUS-berekening", "agrarisch", "Agrarisch",
    "AERIUS-berekening voor agrarische bedrijven",
    "AERIUS-berekening agrarisch en stallen | In2Impact",
    "AERIUS-berekening voor stallen, uitbreidingen en wijzigingen op agrarische bedrijven. Vergund en nieuw naast elkaar, met advies.",
    "Wilt u een stal bouwen, uitbreiden of het stalsysteem wijzigen, dan is een AERIUS-berekening nodig. In2Impact zet de vergunde situatie en de nieuwe situatie naast elkaar en berekent wat de wijziging betekent voor de stikstofdepositie op Natura 2000-gebieden. U weet daarmee of een natuurvergunning nodig is en waar die op moet steunen.",
    "/img/aerius.jpg", "Bospad door een hoog naaldbos met zonlicht tussen de bomen",
    [
        two_col(
            head("Bronnen", "Wat telt mee op een agrarisch bedrijf") + checklist([
                "<strong>Stallen</strong>: aantal dieren per diercategorie en het stalsysteem met de bijbehorende emissiefactor.",
                "<strong>Mestopslag en mestbewerking</strong>, buiten of in een aparte opslag.",
                "<strong>Verkeer</strong>: aan- en afvoer van voer, mest, dieren en melk.",
                "<strong>Werktuigen en installaties</strong>, zoals een trekker, shovel of noodstroomaggregaat.",
            ]),
            head("Referentie", "Vergund tegenover nieuw") +
            "<p>De kern van een agrarische berekening is de vergelijking tussen wat al vergund is en wat u wilt gaan doen. Daarvoor moet duidelijk zijn wat er precies vergund is, en dat blijkt in de praktijk niet altijd eenvoudig.</p>"
            "<p>Sinds een uitspraak van de Raad van State eind 2024 is voor intern salderen, het binnen uw eigen bedrijf wegstrepen van een toename tegen een afname, een vergunning nodig. We helpen u te bepalen wat dat voor uw plan betekent.</p>"),
        section(head("Aanpak", "Zo pakken we het aan") + steps([
                ("Vergunning uitzoeken", "We brengen de vergunde situatie in kaart op basis van uw bestaande vergunningen."),
                ("Plan doorrekenen", "We berekenen de nieuwe situatie en zetten die naast de vergunde situatie."),
                ("Varianten", "We kijken welke stalsystemen of aanpassingen de depositie verlagen."),
                ("Aanvraag", "U krijgt een rapport voor uw aanvraag, en we beantwoorden de vragen van provincie of omgevingsdienst."),
            ]), alt=True),
    ],
    [
        ("Wanneer heb ik als agrarisch bedrijf een AERIUS-berekening nodig?",
         "Bij elke wijziging die de uitstoot kan veranderen: nieuwbouw of uitbreiding van een stal, meer of andere dieren, een ander stalsysteem of extra mestopslag. Ook voor een omgevingsvergunning voor het bouwen van een stal wordt vaak om een berekening gevraagd."),
        ("Mag ik een toename wegstrepen tegen een afname op mijn eigen bedrijf?",
         "Dat heet intern salderen. Sinds een uitspraak van de Raad van State eind 2024 kan dat niet meer zonder natuurvergunning. Het kan nog wel een rol spelen in de onderbouwing van die vergunning."),
        ("Welke gegevens hebben jullie nodig?",
         "Uw huidige vergunningen, het aantal dieren per categorie, de stalsystemen nu en straks, een situatietekening en een inschatting van het verkeer van en naar het bedrijf."),
        ("Kan een emissiearm stalsysteem de depositie verlagen?",
         "Vaak wel. Elk stalsysteem heeft een eigen emissiefactor. We rekenen verschillende systemen voor u door, zodat u ziet wat het oplevert voordat u investeert."),
        ("Wie beoordeelt de berekening?",
         "Meestal de provincie of de omgevingsdienst die namens de provincie werkt. Stellen zij vragen, dan beantwoorden we die samen met u."),
    ],
    "aerius",
    [("AERIUS-berekening", "/aerius-berekening/"), ("Kosten", "/kosten/"), ("Offerte aanvragen", "/contact/?dienst=aerius")],
    "AERIUS-berekening agrarisch bedrijf")

# ---------- AERIUS: zonnepark-windpark ----------
sector_page("aerius", "/aerius-berekening/", "AERIUS-berekening", "zonnepark-windpark", "Zonnepark en windpark",
    "AERIUS-berekening voor zonnepark en windpark",
    "AERIUS-berekening zonnepark en windpark | In2Impact",
    "Stikstofberekening voor de aanleg van zonneparken, windparken en kabeltracés. Bouw- en gebruiksfase, meestal binnen enkele werkdagen.",
    "Voor de aanleg van een zonnepark of windpark is bijna altijd een AERIUS-berekening nodig. Het bouwmaterieel en het bouwverkeer stoten stikstof uit, en die neerslag op Natura 2000-gebieden moet berekend worden voordat de omgevingsvergunning wordt verleend. In2Impact maakt deze berekening voor de aanlegfase en de gebruiksfase, meestal binnen enkele werkdagen nadat de gegevens compleet zijn.",
    "/img/hero.jpg", "Zonnepanelen in een zonnepark op een grasveld onder een blauwe lucht met wolken",
    [
        two_col(
            head("Aanlegfase", "Wat telt mee bij de aanleg") + checklist([
                "<strong>Zonnepark</strong>: heimachines of schroeven voor de onderconstructie, grondwerk, kabelploeg en de aanvoer van panelen en frames.",
                "<strong>Windpark</strong>: funderingen met heipalen en beton, kraanopstelplaatsen, zware hijskranen en transport van turbineonderdelen.",
                "<strong>Kabeltracé</strong>: graafmachines, kabelploegen en gestuurde boringen onder wegen en watergangen.",
                "<strong>Inkoopstation of transformator</strong>: fundering, aanvoer en montage.",
            ]),
            head("Gebruiksfase", "En als het park er staat") +
            "<p>Een zon- of windpark stoot in gebruik nauwelijks stikstof uit. Alleen onderhoud en inspectie leveren enkele voertuigbewegingen op. De berekening draait daarom vooral om de aanlegfase. Die moet wel goed onderbouwd zijn, want juist daar stelt de vergunningverlener vragen.</p>"
            "<p>Denk ook aan de ontmanteling na de levensduur. Sommige bevoegde gezagen vragen daar al naar bij de vergunning.</p>"),
        section(head("Valkuilen", "Waar we op letten") + checklist([
                "<strong>Lange tracés</strong>: een kabeltracé loopt soms langs meerdere Natura 2000-gebieden. We delen het werk op in werkvakken, zodat de berekening klopt met de werkelijke inzet.",
                "<strong>Transportroutes</strong>: zware transporten rijden vaak een andere route dan het gewone bouwverkeer.",
                "<strong>Planning</strong>: wordt het park in fases gebouwd, dan rekenen we per jaar.",
                "<strong>Maatregelen</strong>: elektrisch materieel en minder transportbewegingen kunnen een toename voorkomen. Dat rekenen we vooraf door.",
            ]), alt=True),
    ],
    [
        ("Heb ik voor een zonnepark een AERIUS-berekening nodig?",
         "Bijna altijd. Niet voor het gebruik, maar voor de aanleg: het materieel en het bouwverkeer stoten stikstof uit. De gemeente of provincie vraagt de berekening bij de omgevingsvergunning."),
        ("Hoe lang duurt een AERIUS-berekening voor een zonnepark?",
         "Voor een overzichtelijk zonnepark heeft u het rapport meestal binnen enkele werkdagen nadat de gegevens compleet zijn. Bij een windpark of een lang kabeltracé duurt het wat langer."),
        ("Welke gegevens hebben jullie nodig?",
         "Een inrichtingstekening, de bouwplanning, het type fundering of onderconstructie, de lengte van de kabels en een inschatting van materieel en transport. Heeft u nog geen aannemer, dan werken we met onderbouwde kentallen."),
        ("Moet het kabeltracé apart berekend worden?",
         "Het kabeltracé hoort bij het project en telt dus mee. Bij een lang tracé verdelen we het in werkvakken, zodat de depositie op de goede plek terechtkomt."),
        ("Wat als de aanleg toch een toename geeft?",
         "Dan kijken we eerst naar maatregelen, zoals elektrisch materieel of een andere fasering. Blijft er een toename over, dan is een natuurvergunning nodig en helpen we met de onderbouwing."),
    ],
    "aerius",
    [("AERIUS-berekening", "/aerius-berekening/"), ("Stikstof in de bouwfase", "/aerius-berekening/infra-bouwfase/"), ("Kosten", "/kosten/")],
    "AERIUS-berekening zonnepark en windpark")

# ---------- AERIUS: infra-bouwfase ----------
sector_page("aerius", "/aerius-berekening/", "AERIUS-berekening", "infra-bouwfase", "Infra en bouwfase",
    "AERIUS-berekening voor de bouwfase van infra",
    "AERIUS-berekening bouwfase infra en GWW | In2Impact",
    "Stikstof van bouwmaterieel en bouwverkeer bij wegen, bruggen, kademuren en dijken berekend met AERIUS. Met maatregelen om de depositie te verlagen.",
    "Bij wegen, bruggen, kademuren en dijken komt de stikstof vooral uit de bouwfase: graafmachines, heistellingen, asfaltploegen, vrachtwagens en schepen. Sinds de bouwvrijstelling in 2022 door de Raad van State is vernietigd, moet die uitstoot altijd worden beoordeeld. In2Impact berekent de bouwfase met AERIUS Calculator en laat zien met welke maatregelen u een toename voorkomt.",
    "/img/mki.jpg", "Ingenieur tekent met potlood en liniaal aan een constructietekening op een bureau",
    [
        two_col(
            head("Bronnen", "Wat telt mee in de bouwfase") + checklist([
                "<strong>Grondverzet</strong>: graafmachines, shovels, dumpers en de afvoer of aanvoer van grond.",
                "<strong>Funderingen en damwanden</strong>: heistellingen, trilblokken en kranen.",
                "<strong>Verharding</strong>: asfaltploegen, walsen en aanvoer van asfalt of beton.",
                "<strong>Werken op het water</strong>: duwbakken, werkschepen en kranen op pontons.",
                "<strong>Bouwverkeer</strong>: vrachtwagens en busjes van en naar het werk.",
            ]),
            head("Ervaring", "Wij kennen de uitvoering") +
            "<p>We hebben bij aannemers en ingenieursbureaus gewerkt en weten hoe een werk in de praktijk wordt uitgevoerd. Daardoor sluit de materieelinzet in de berekening aan op de werkelijke uitvoering. Dat voorkomt vragen van de vergunningverlener en verrassingen tijdens het werk.</p>"
            "<p>Werkt u aan een tender? Dan combineren we de AERIUS-berekening graag met een <a href=\"/mki-berekening/aanbesteding/\">MKI-berekening voor de aanbesteding</a>.</p>"),
        section(head("Maatregelen", "Zo verlaagt u de stikstof van de bouw") + checklist([
                "<strong>Elektrisch materieel</strong>: elektrische graafmachines, kranen en trilblokken stoten op de bouwplaats geen stikstof uit.",
                "<strong>Schoner dieselmaterieel</strong>: machines met een nieuwere emissieklasse stoten veel minder uit dan oudere.",
                "<strong>Transport over water</strong>: één duwbak vervangt veel vrachtwagens, al telt de scheepvaart zelf ook mee.",
                "<strong>Fasering</strong>: werk spreiden of anders plannen kan de depositie per jaar verlagen.",
            ]), alt=True),
    ],
    [
        ("Moet de bouwfase van een infraproject altijd berekend worden?",
         "Ja. Sinds de Raad van State in november 2022 de bouwvrijstelling heeft vernietigd, moet ook de tijdelijke uitstoot van de bouw worden beoordeeld. Een AERIUS-berekening is daarvoor de gangbare manier."),
        ("Telt scheepvaart mee in de berekening?",
         "Ja. Werkschepen, duwbakken en kranen op pontons zijn bronnen die we meenemen. Bij kade- en oeverwerken is scheepvaart vaak een groot deel van de uitstoot."),
        ("Welke gegevens hebben jullie nodig?",
         "Een uitvoeringsplanning of fasering, de materieelinzet met draaiuren, het type en de emissieklasse van de machines en de aan- en afvoer van materialen. Ontbreekt er iets, dan maken we een onderbouwde aanname."),
        ("Kunnen jullie de berekening maken voordat er een aannemer is?",
         "Ja. We maken dan een berekening op basis van een realistische werkwijze. Als de aannemer bekend is, kunnen we de berekening actualiseren met zijn materieel."),
        ("Wat levert elektrisch materieel op?",
         "Elektrisch materieel stoot op de bouwplaats geen stikstof uit. Vaak is het genoeg om de zwaarste machines elektrisch uit te voeren. We rekenen voor u uit welke machines het meeste verschil maken."),
    ],
    "aerius",
    [("AERIUS-berekening", "/aerius-berekening/"), ("MKI voor kademuren en dijken", "/mki-berekening/kademuren-dijken/"),
     ("MKI in aanbestedingen", "/mki-berekening/aanbesteding/"), ("Kosten", "/kosten/")],
    "AERIUS-berekening bouwfase infra")

# ==================================================================
# MKI
# ==================================================================
MKI_FAQ = [
    ("Wat is een MKI-berekening?",
     "Een MKI-berekening bepaalt de Milieukostenindicator van een ontwerp: alle milieueffecten over de hele levensloop, "
     "omgerekend naar één bedrag in euro's. Hoe lager de MKI, hoe kleiner de milieu-impact."),
    ("Wat is een goede MKI-waarde?",
     "Er is geen vaste goede waarde, want de MKI hangt af van de soort en de omvang van het bouwwerk. Wat telt is de vergelijking: "
     "met de referentie of de drempel uit de uitvraag, of tussen varianten. Daarom vergelijken we vaak per eenheid, zoals per "
     "vierkante meter brugdek of per strekkende meter kade."),
    ("Wat is het verschil tussen MKI en MPG?",
     'Ze gebruiken dezelfde rekenmethode. De MKI wordt vooral gebruikt voor GWW-projecten en aanbestedingen. De '
     '<a href="/mpg-berekening/">MPG</a> is de variant voor gebouwen, per vierkante meter per jaar, en is verplicht bij nieuwbouw.'),
    ("Wat levert een lage MKI op in een aanbesteding?",
     'Veel opdrachtgevers geven een fictieve korting op uw inschrijfprijs als uw MKI lager is. Een goed onderbouwde MKI kan zo het '
     'verschil maken bij de gunning. Meer daarover op de pagina <a href="/mki-berekening/aanbesteding/">MKI in aanbestedingen</a>.'),
    ("Welke gegevens hebben jullie nodig?",
     "Tekeningen of een ontwerp met hoeveelheden, de gekozen materialen en de eisen uit de uitvraag. Ontbreekt er iets, dan zoeken we het samen uit."),
    ("Is een nieuw, duurzaam materiaal altijd beter voor de MKI?",
     "Nee. Sommige nieuwe materialen hebben nog een hoge milieubelasting bij de productie, of moeten zwaarder worden uitgevoerd omdat "
     "de regelgeving er nog niet op is ingericht. Een vertrouwd materiaal, slim toegepast of hergebruikt, scoort soms beter. Dat rekenen we per project na."),
    ("Wat als er geen milieugegevens zijn van een product?",
     "Dan zoeken we in de Nationale Milieudatabase naar het product dat er het dichtst bij komt, of rekenen we met een "
     "milieuproductverklaring (EPD) van de leverancier. We geven altijd aan welke aannames we hebben gedaan."),
    ("Wat kost een MKI-berekening?",
     f"Meestal {prijs('mki_basis')} excl. btw voor één ontwerp en {prijs('mki_tender')} voor een aanbesteding met varianten. "
     'Het hangt af van de omvang van het ontwerp. Zie de pagina <a href="/kosten/">kosten</a>. Na de intake krijgt u een offerte op maat.'),
]

mki_body = f'''{page_hero([("Home", "/"), ("MKI-berekening", "/mki-berekening/")], "Milieukosten", "MKI-berekening laten maken",
    "Een MKI-berekening drukt de milieu-impact van uw ontwerp uit in euro's: de Milieukostenindicator. In2Impact rekent met DuboCalc en de Nationale Milieudatabase, volgens de landelijke Bepalingsmethode Milieuprestatie Bouwwerken. We laten zien waar de milieukosten zitten en rekenen varianten door die de MKI verlagen, zodat u sterker staat in een aanbesteding.",
    "/img/mki.jpg", "Ingenieur tekent met potlood en liniaal aan een constructietekening op een bureau")}

  {two_col(
    head("Wat het is", "Wat een MKI-berekening laat zien") +
    "<p>Elk materiaal in uw ontwerp heeft impact op het milieu: bij het maken, het vervoer, het onderhoud en het slopen. We rekenen die impact voor het hele ontwerp uit en zetten hem om in één bedrag: de MKI. Zo kunt u ontwerpen en materialen eerlijk met elkaar vergelijken.</p>"
    "<p>We rekenen volgens de vaste landelijke methode, met gegevens uit de Nationale Milieudatabase. Dat is wat opdrachtgevers en toetsers verwachten. Sinds 1 juli 2026 geldt versie 2.0 van de Bepalingsmethode, met meer milieucategorieën. Uitkomsten van oudere berekeningen zijn daardoor niet altijd één op één te vergelijken.</p>",
    head("Wanneer nodig", "Waar u de MKI voor gebruikt") + checklist([
        "<strong>Aanbestedingen</strong>, waar een lage MKI u een voordeel geeft op uw inschrijving, bijvoorbeeld bij Rijkswaterstaat, ProRail en gemeenten.",
        "<strong>GWW-projecten</strong>, zoals bruggen, kademuren, wegen, dijken en kabeltracés.",
        "<strong>Ontwerpkeuzes</strong>, om te zien welk materiaal of welke variant de meeste milieuwinst geeft.",
        '<strong>Gebouwen</strong>: daar heet het de <a href="/mpg-berekening/">MPG</a>, verplicht bij de vergunning.',
    ]))}

  {section(head("Per sector", "MKI-berekening voor uw type project", "Bij elk soort bouwwerk zit de milieuwinst ergens anders. Lees wat er bij uw project speelt.") + cards(MKI_SECTOREN), alt=True)}

  <section class="block" aria-labelledby="mki-cyclus">
    <div class="wrap">
      {head("De hele levensloop", "Wat er in de MKI meetelt", "De MKI kijkt naar de hele levensloop van een bouwwerk, in vaste fases. Daardoor telt niet alleen het materiaal mee, maar ook vervoer, onderhoud en wat er aan het eind met het materiaal gebeurt.", "mki-cyclus")}
      <ol class="phases">
        <li><span>A1–A3</span><strong>Productie</strong>Grondstoffen winnen en materialen maken.</li>
        <li><span>A4–A5</span><strong>Bouw</strong>Vervoer naar de bouwplaats en het bouwen zelf.</li>
        <li><span>B1–B7</span><strong>Gebruik</strong>Onderhoud, reparatie en vervanging.</li>
        <li><span>C1–C4</span><strong>Sloop</strong>Slopen, afvoeren en verwerken.</li>
        <li><span>D</span><strong>Hergebruik</strong>Wat het materiaal daarna nog oplevert.</li>
      </ol>
    </div>
  </section>

  <section class="block alt" aria-labelledby="mki-omlaag">
    <div class="wrap">
      {head("Ons advies", "Zo krijgen we de MKI omlaag", "De grootste winst zit zelden in één materiaal. Hij zit in een reeks slimme keuzes in het ontwerp. Dit zijn de knoppen waar we in elk project naar kijken.", "mki-omlaag")}
      <div class="levers">
        <div><h3>Eerst hergebruik</h3><p>Kunnen bestaande pijlers, liggers of landhoofden blijven staan? Renoveren of deels hergebruiken scoort vaak beter dan alles nieuw bouwen.</p></div>
        <div><h3>Hout waar het kan</h3><p>Gelamineerd naaldhout uit duurzaam beheerde bossen legt CO₂ vast en is demontabel. Bij loop- en fietsbruggen scoort hout vaak een veelvoud lager dan staal.</p></div>
        <div><h3>Licht bouwen telt dubbel</h3><p>Een lichter dek vraagt een kleinere fundering. Wat je bovenin bespaart, scheelt onderin nog een keer.</p></div>
        <div><h3>Dichtbij inkopen</h3><p>Prefab-elementen van een fabriek in de buurt houden het vervoer naar de bouwplaats, fase A4, laag.</p></div>
        <div><h3>Tijdelijk is herbruikbaar</h3><p>Huurbruggen en stalen buispalen die later opnieuw ingezet worden, wegen veel minder zwaar dan tijdelijk beton dat weer gesloopt moet worden.</p></div>
        <div><h3>Nieuw is niet altijd beter</h3><p>Nieuwe materialen zoals biocomposiet of geopolymeerbeton klinken duurzaam, maar scoren niet altijd lager. We rekenen het na met onafhankelijke gegevens, niet met de claims van een leverancier.</p></div>
      </div>
      <p class="note">Steeds meer aanbestedingen werken met een MKI-drempel. Kom je erboven, dan telt je inschrijving niet mee. Kom je eronder, dan levert elke euro minder MKI voordeel op. Daarom kijken we vroeg in het ontwerp mee, als keuzes nog makkelijk te veranderen zijn.</p>
    </div>
  </section>

  {section(head("Werkwijze", "Van ontwerp tot MKI") + steps([
        ("Intake", "We bespreken waar de berekening voor is, de eisen uit de uitvraag en de tekeningen en hoeveelheden die er zijn."),
        ("Rekenmodel", "We zetten materialen, hoeveelheden, transport en levensduur in een rekenmodel, zoals DuboCalc."),
        ("Varianten en advies", "We laten zien waar de grootste milieukosten zitten en welke keuzes de MKI omlaag brengen."),
        ("Rapport", "U krijgt een helder rapport dat de opdrachtgever kan controleren. Vragen daarover beantwoorden wij."),
    ]) + '<p class="note">Bij een aanbesteding telt elke euro MKI. Daarom denken we graag vroeg mee in het ontwerp, zodat de berekening uw inschrijving echt sterker maakt.</p>')}

  {faq_section("Vragen over de MKI-berekening", MKI_FAQ, alt=True)}

  {cta("mki")}'''

PAGINAS.append(dict(
    path="/mki-berekening/", nav="mki", og="/img/mki.jpg",
    crumbs=[("Home", "/"), ("MKI-berekening", "/mki-berekening/")],
    title="MKI-berekening laten maken | In2Impact",
    desc="MKI-berekening met DuboCalc en de Nationale Milieudatabase. We rekenen varianten door om uw MKI te verlagen. Reactie binnen één werkdag.",
    service={"name": "MKI-berekening", "type": "Milieukostenindicator (MKI) berekening"},
    faq=MKI_FAQ, body=mki_body))

# ---------- MKI: aanbesteding ----------
sector_page("mki", "/mki-berekening/", "MKI-berekening", "aanbesteding", "Aanbesteding",
    "MKI verlagen voor uw aanbesteding",
    "MKI verlagen voor uw aanbesteding | In2Impact",
    "Een lagere MKI kan voordeel opleveren bij een tender. Wij rekenen varianten door en onderbouwen de MKI-waarde voor uw inschrijving.",
    "In veel aanbestedingen levert een lagere MKI een fictieve korting op uw inschrijfprijs op, of is er een maximale MKI waar u onder moet blijven. In2Impact rekent uw ontwerp en varianten door in DuboCalc, zoekt de keuzes die de MKI het meest verlagen en onderbouwt de waarde zo dat hij een controle door de opdrachtgever doorstaat.",
    "/img/mki.jpg", "Ingenieur tekent met potlood en liniaal aan een constructietekening op een bureau",
    [
        two_col(
            head("Zo werkt het", "Hoe de MKI meetelt in een tender") +
            "<p>Opdrachtgevers als Rijkswaterstaat, ProRail, provincies en gemeenten nemen de MKI op als gunningscriterium. Hoe lager uw MKI, hoe hoger de fictieve korting op uw prijs. Soms geldt daarnaast een plafond: komt u erboven, dan doet uw inschrijving niet mee.</p>"
            "<p>Na de gunning moet u de aangeboden MKI ook waarmaken. Opdrachtgevers controleren dat tijdens of na de uitvoering. Een MKI die alleen op papier klopt, kan u daarom later geld kosten.</p>",
            head("Onze aanpak", "Wat wij in een tender doen") + checklist([
                "<strong>Uitvraag lezen</strong>: welke methode, welke systeemgrenzen en welke referentie gelden.",
                "<strong>Grootste posten vinden</strong>: meestal zit 80% van de MKI in een paar onderdelen.",
                "<strong>Varianten doorrekenen</strong>: materialen, hergebruik, transport en werkwijze.",
                "<strong>Onderbouwen</strong>: een DuboCalc-bestand en rapport die de controle doorstaan.",
                "<strong>Haalbaar houden</strong>: alleen aanbieden wat u in de uitvoering echt kunt leveren.",
            ])),
        section(head("Ervaring", "Waarom ervaring met tenders telt") +
            "<p class=\"answer\" style=\"margin-top:18px\">We hebben zelf tenders meegemaakt bij aannemers en ingenieursbureaus. We weten dat de MKI moet passen bij de prijs, de planning en de uitvoeringsmethode, en dat er weinig tijd is. Daarom werken we met korte lijnen naar het tenderteam en leveren we tussentijds op, zodat u op tijd kunt bijsturen.</p>", alt=True),
    ],
    [
        ("Hoeveel levert een lagere MKI op in een aanbesteding?",
         "Dat verschilt per aanbesteding. De opdrachtgever bepaalt in de uitvraag hoeveel fictieve korting elke euro lagere MKI oplevert. We rekenen voor u uit wat een verlaging waard is, zodat u kunt afwegen of een duurzamere variant zich terugverdient."),
        ("Wanneer moeten we beginnen met de MKI-berekening?",
         "Zo vroeg mogelijk in de tenderfase. Als het ontwerp nog niet vastligt, zijn de grootste verlagingen mogelijk. Aan het eind kunnen we vaak alleen nog details aanpassen."),
        ("Controleert de opdrachtgever de MKI na de gunning?",
         "Vaak wel. De aangeboden MKI wordt een contracteis. Daarom zorgen we dat de berekening aansluit op wat u echt gaat bouwen en welke producten u echt gaat gebruiken."),
        ("Welke software gebruiken jullie?",
         "Voor GWW-tenders rekenen we met DuboCalc en de Nationale Milieudatabase, zoals Rijkswaterstaat en de meeste andere opdrachtgevers voorschrijven."),
        ("Wat als een product niet in de Nationale Milieudatabase staat?",
         "Dan rekenen we met het product dat er het dichtst bij komt of met een milieuproductverklaring (EPD) van de leverancier, als de uitvraag dat toestaat. We leggen de aannames vast, zodat ze bij controle overeind blijven."),
        ("Kunnen jullie ook de EMVI-tekst over duurzaamheid helpen schrijven?",
         "Ja. Vanuit de berekening kunnen we de onderbouwing van uw duurzaamheidsmaatregelen in heldere taal aanleveren voor uw plan van aanpak."),
    ],
    "mki",
    [("MKI-berekening", "/mki-berekening/"), ("Stikstof in de bouwfase", "/aerius-berekening/infra-bouwfase/"), ("Kosten", "/kosten/")],
    "MKI-berekening voor aanbestedingen", faq_title="Vragen over MKI in aanbestedingen")

# ---------- MKI: wegen-fietspaden ----------
sector_page("mki", "/mki-berekening/", "MKI-berekening", "wegen-fietspaden", "Wegen en fietspaden",
    "MKI-berekening voor wegen en fietspaden",
    "MKI-berekening wegen en fietspaden | In2Impact",
    "MKI-berekening voor wegen, fietspaden en verhardingen. Asfalt, beton, fundering en onderhoud vergeleken, met varianten die de MKI verlagen.",
    "Bij wegen en fietspaden zit de MKI vooral in de verharding, de fundering en het onderhoud over de levensduur. In2Impact berekent de MKI van uw ontwerp in DuboCalc en vergelijkt varianten, zoals asfalt met een hoog aandeel hergebruik, beton of een andere funderingsopbouw, zodat u kiest op basis van cijfers.",
    "/img/gww.jpg", "Grachtenpanden en een kademuur langs een gracht in de avondschemering",
    [
        two_col(
            head("Waar de MKI zit", "De grootste posten bij verhardingen") + checklist([
                "<strong>Asfalt</strong>: de hoeveelheid bitumen, het aandeel hergebruikt asfalt en de productietemperatuur.",
                "<strong>Fundering</strong>: menggranulaat, zand en eventuele stabilisatie, plus het transport ervan.",
                "<strong>Onderhoud</strong>: hoe vaak een deklaag vervangen moet worden over de levensduur.",
                "<strong>Grondwerk en transport</strong>: afvoer van oude verharding en aanvoer van nieuwe materialen.",
            ]),
            head("Varianten", "Wat we doorrekenen") +
            "<p>We vergelijken bijvoorbeeld asfalt met beton voor een fietspad, een dunnere opbouw met een betere fundering, of hergebruik van de bestaande fundering. Omdat onderhoud over de hele levensduur meetelt, kan een duurdere deklaag die langer meegaat beter uitpakken dan de goedkoopste.</p>"
            "<p>We letten erop dat de levensduur en het onderhoud in de berekening realistisch zijn. Daar zit bij wegen vaak het verschil tussen een sterke en een kwetsbare berekening.</p>"),
    ],
    [
        ("Is een betonnen fietspad beter voor de MKI dan asfalt?",
         "Dat hangt af van de opbouw, de levensduur en het onderhoud. Beton gaat vaak langer mee, asfalt kan een hoog aandeel hergebruikt materiaal hebben. We rekenen beide door voor uw situatie."),
        ("Telt het onderhoud mee in de MKI?",
         "Ja. De MKI kijkt naar de hele levensduur, dus ook naar het vervangen van deklagen en ander onderhoud. Bij wegen is dat vaak een groot deel van de totale MKI."),
        ("Welke gegevens hebben jullie nodig?",
         "Dwarsprofielen of een verhardingsopbouw, de oppervlakten, de gekozen materialen en de uitgangspunten voor levensduur en onderhoud uit de uitvraag."),
        ("Helpt hergebruik van de bestaande verharding?",
         "Meestal wel. Hergebruik van asfalt of funderingsmateriaal bespaart nieuwe grondstoffen en transport. Hoeveel het scheelt, hangt af van de toepassing."),
        ("Kunnen jullie ook een wegontwerp voor een tender doorrekenen?",
         'Ja. Zie ook de pagina <a href="/mki-berekening/aanbesteding/">MKI in aanbestedingen</a>.'),
    ],
    "mki",
    [("MKI-berekening", "/mki-berekening/"), ("MKI in aanbestedingen", "/mki-berekening/aanbesteding/"), ("Kosten", "/kosten/")],
    "MKI-berekening wegen en fietspaden")

# ---------- MKI: bruggen-viaducten ----------
sector_page("mki", "/mki-berekening/", "MKI-berekening", "bruggen-viaducten", "Bruggen en viaducten",
    "MKI-berekening voor bruggen en viaducten",
    "MKI-berekening bruggen en viaducten | In2Impact",
    "MKI-berekening voor bruggen en viaducten in staal, beton of hout. We vergelijken varianten en laten zien waar de milieuwinst zit.",
    "Bij een brug of viaduct bepalen het materiaal van het dek, de fundering en het onderhoud samen de MKI. In2Impact rekent uw ontwerp door en vergelijkt varianten in staal, beton en hout, zodat u ziet welke brug het laagst scoort. Bij loop- en fietsbruggen scoort hout vaak een veelvoud lager dan staal.",
    "/img/mki.jpg", "Ingenieur tekent met potlood en liniaal aan een constructietekening op een bureau",
    [
        two_col(
            head("Materialen", "Staal, beton of hout") +
            "<p>Staal is sterk en licht, maar de productie is energie-intensief. Beton is goedkoop en duurzaam in gebruik, maar zwaar, wat een grotere fundering vraagt. Gelamineerd hout uit duurzaam beheerde bossen legt CO₂ vast en scoort bij lichte bruggen vaak het best, mits het goed tegen vocht beschermd wordt.</p>"
            "<p>Welke variant wint, hangt af van de overspanning, de belasting en het onderhoud. Daarom rekenen we het per brug na.</p>",
            head("Waar de winst zit", "Knoppen bij bruggen") + checklist([
                "<strong>Hergebruik</strong>: kunnen bestaande landhoofden of pijlers blijven staan?",
                "<strong>Licht bouwen</strong>: een lichter dek vraagt een kleinere fundering.",
                "<strong>Onderhoud</strong>: conservering van staal en vervanging van slijtlagen tellen mee.",
                "<strong>Transport</strong>: prefab uit een fabriek in de buurt houdt fase A4 laag.",
            ])),
    ],
    [
        ("Is een houten brug altijd beter voor de MKI?",
         "Niet altijd. Bij loop- en fietsbruggen scoort hout vaak het best. Bij zware verkeersbruggen of lange overspanningen kan een andere oplossing beter uitpakken. We rekenen de varianten voor uw brug door."),
        ("Telt de fundering mee in de MKI van een brug?",
         "Ja. De fundering is vaak een groot deel van de MKI. Een lichter dek levert daardoor dubbele winst op: minder materiaal bovenin en een kleinere fundering."),
        ("Telt het onderhoud mee?",
         "Ja. Conserveren van staal, vervangen van slijtlagen en ander onderhoud over de levensduur tellen mee in de MKI."),
        ("Welke gegevens hebben jullie nodig?",
         "Ontwerptekeningen met hoeveelheden, de materialen van dek, onderbouw en fundering, en de uitgangspunten voor levensduur en onderhoud."),
        ("Kunnen jullie een bestaande brug vergelijken met vervanging?",
         "Ja. We vergelijken renovatie of gedeeltelijk hergebruik met volledige vervanging. Hergebruik scoort vaak beter dan alles nieuw bouwen."),
    ],
    "mki",
    [("MKI-berekening", "/mki-berekening/"), ("MKI voor kademuren en dijken", "/mki-berekening/kademuren-dijken/"),
     ("MKI in aanbestedingen", "/mki-berekening/aanbesteding/"), ("Kosten", "/kosten/")],
    "MKI-berekening bruggen en viaducten")

# ---------- MKI: kademuren-dijken ----------
sector_page("mki", "/mki-berekening/", "MKI-berekening", "kademuren-dijken", "Kademuren en dijken",
    "MKI-berekening voor kademuren en dijken",
    "MKI-berekening kademuren, oevers en dijken | In2Impact",
    "MKI-berekening voor kademuren, oevers en dijkversterkingen. Damwanden, deksloven, verankering en grondwerk vergeleken.",
    "Bij een kademuur of oever zit de MKI vooral in de damwand, de deksloof, de verankering en het transport. Bij dijkversterkingen is het grondverzet vaak de grootste post. In2Impact rekent uw ontwerp door en vergelijkt varianten, zoals een stalen damwand met betonnen deksloof tegenover hout of een andere constructie.",
    "/img/gww.jpg", "Grachtenpanden en een kademuur langs een gracht in de avondschemering",
    [
        two_col(
            head("Kademuren en oevers", "Waar de MKI zit") + checklist([
                "<strong>Damwand</strong>: staal is vaak de grootste post. De lengte en het profiel maken veel uit.",
                "<strong>Deksloof</strong>: hoeveelheid beton en wapening.",
                "<strong>Verankering</strong>: groutankers, ankerpalen of een ankerwand.",
                "<strong>Transport</strong>: over de weg of over het water.",
                "<strong>Tijdelijke werken</strong>: een tijdelijke damwand die terug kan naar de leverancier weegt veel lichter.",
            ]),
            head("Dijken", "Dijkversterking en grondwerk") +
            "<p>Bij een dijkversterking gaat het vaak om grote hoeveelheden grond en klei. Dan bepalen de herkomst en het transport een groot deel van de MKI. Klei of grond uit de buurt hergebruiken scheelt veel, net als transport over water in plaats van over de weg.</p>"
            "<p>Constructieve elementen, zoals een damwand in de dijk, rekenen we op dezelfde manier door als bij een kademuur.</p>"),
    ],
    [
        ("Wat bepaalt de MKI van een kademuur het meest?",
         "Meestal de damwand en de deksloof. Een korter of lichter damwandprofiel, minder beton in de sloof of hergebruik van delen van de bestaande kade kan veel schelen."),
        ("Is een houten kademuur beter voor de MKI dan staal?",
         "Bij lage kades en beschoeiingen vaak wel. Bij hogere kerende hoogtes is hout niet altijd mogelijk of moet het vaker vervangen worden. We rekenen beide varianten over de levensduur door."),
        ("Telt een tijdelijke damwand mee?",
         "Ja, maar een damwand die na het werk terug gaat naar de leverancier en opnieuw wordt gebruikt, telt veel minder zwaar mee dan materiaal dat achterblijft."),
        ("Wat scheelt transport over water?",
         "Per ton vervoerd materiaal is transport over water meestal gunstiger dan over de weg. Bij kades en dijken is dat vaak een logische keuze."),
        ("Doen jullie ook de AERIUS-berekening voor de uitvoering?",
         'Ja. Bij kade- en dijkwerken is vaak ook een stikstofberekening voor de bouwfase nodig. Zie <a href="/aerius-berekening/infra-bouwfase/">AERIUS voor de bouwfase</a>.'),
    ],
    "mki",
    [("MKI-berekening", "/mki-berekening/"), ("Stikstof in de bouwfase", "/aerius-berekening/infra-bouwfase/"),
     ("MKI in aanbestedingen", "/mki-berekening/aanbesteding/"), ("Kosten", "/kosten/")],
    "MKI-berekening kademuren en dijken")

# ==================================================================
# MPG
# ==================================================================
MPG_FAQ = [
    ("Wanneer is een MPG-berekening verplicht?",
     "Bij nieuwbouw van woningen en kantoren, en sinds 1 juli 2026 ook van onder meer scholen, winkels, zorggebouwen en bedrijfshallen. "
     "De berekening hoort bij de aanvraag van de omgevingsvergunning of bij de bouwmelding."),
    ("Wat is er op 1 juli 2026 veranderd?",
     "Versie 2.0 van de Bepalingsmethode Milieuprestatie Bouwwerken is ingegaan, met meer milieucategorieën. De eisen zijn daarop aangepast: "
     "voor kantoren is de eis aangescherpt, er gelden voor het eerst eisen voor meer soorten gebouwen en voor kleine woningen en niet-compacte kantoren geldt een soepelere eis."),
    ("Wat is het verschil tussen MPG en MKI?",
     'Ze gebruiken dezelfde rekenmethode. De MPG is de milieuprestatie van een gebouw, uitgedrukt per vierkante meter per jaar. '
     'De <a href="/mki-berekening/">MKI</a> wordt vooral in de GWW en bij aanbestedingen gebruikt.'),
    ("Wat als mijn ontwerp niet aan de MPG-eis voldoet?",
     "Dan zoeken we waar de grootste milieukosten zitten en rekenen we alternatieven door, zoals een andere fundering, vloer, gevel of isolatie. "
     "Vaak zijn een paar gerichte keuzes genoeg."),
    ("Welke gegevens hebben jullie nodig?",
     "Tekeningen (plattegronden, gevels, doorsneden), een materiaalstaat of bestek en de installaties. Hoe completer, hoe nauwkeuriger de berekening."),
    ("Tellen installaties mee in de MPG?",
     "Ja. Ook installaties zoals een warmtepomp, zonnepanelen en ventilatie hebben een milieubelasting die meetelt."),
    ("Geldt de MPG ook bij verbouw?",
     "De wettelijke MPG-eis geldt voor nieuwbouw. Bij renovatie of transformatie is een berekening niet verplicht, maar wel nuttig als u wilt laten zien hoeveel milieuwinst hergebruik oplevert."),
    ("Wat kost een MPG-berekening?",
     f"Meestal {prijs('mpg_woning')} excl. btw voor een woning en {prijs('mpg_utiliteit')} voor een kantoor of utiliteitsgebouw. "
     'Zie de pagina <a href="/kosten/">kosten</a>. Na een korte intake krijgt u een offerte op maat.'),
]

mpg_body = f'''{page_hero([("Home", "/"), ("MPG-berekening", "/mpg-berekening/")], "Gebouwen", "MPG-berekening laten maken",
    "Een MPG-berekening bepaalt de milieuprestatie van een gebouw: de milieu-impact van alle materialen, per vierkante meter per jaar. Bij nieuwbouw van woningen, kantoren en sinds 1 juli 2026 ook van onder meer scholen, winkels en bedrijfshallen moet u aantonen dat het gebouw onder de wettelijke MPG-eis blijft. In2Impact maakt de berekening voor uw omgevingsvergunning of bouwmelding en laat zien hoe u met slimme materiaalkeuzes ruim onder de eis blijft.",
    "/img/gww.jpg", "Grachtenpanden en een kademuur langs een gracht in de avondschemering")}

  {two_col(
    head("Wat het is", "Wat een MPG-berekening laat zien") +
    "<p>De MPG staat voor Milieuprestatie Gebouwen. We nemen alle materialen in het gebouw mee, van fundering tot dak en installaties, en berekenen hun milieubelasting over de hele levensduur. De uitkomst is een bedrag in euro's per vierkante meter bruto vloeroppervlak per jaar. Hoe lager, hoe beter.</p>"
    "<p>We rekenen volgens de Bepalingsmethode Milieuprestatie Bouwwerken, met een erkend rekeninstrument en gegevens uit de Nationale Milieudatabase. Sinds 1 juli 2026 geldt versie 2.0 van die methode, met aangepaste eisen.</p>",
    head("Voor wie", "Voor wie we MPG-berekeningen maken") + checklist([
        "<strong>Aannemers en bouwbedrijven</strong>, voor de bouwmelding en de dossiers onder de Wet kwaliteitsborging.",
        "<strong>Ontwikkelaars en woningcorporaties</strong>, voor woningbouwprojecten en vergelijking van bouwsystemen.",
        "<strong>Architecten</strong>, die in het ontwerp willen weten welke materiaalkeuze het verschil maakt.",
        "<strong>Particulieren</strong> die een eigen woning bouwen en een MPG nodig hebben voor de vergunning.",
    ]))}

  {section(head("Ons advies", "Zo blijft u onder de MPG-eis", "Een MPG-berekening is meer dan een vinkje voor de vergunning. Vroeg in het ontwerp doorgerekend, laat hij zien waar de winst zit.") + checklist([
        "<strong>Fundering en vloeren</strong>: vaak de grootste post. Een lichter gebouw vraagt minder fundering.",
        "<strong>Hout en biobased materialen</strong>: houtskeletbouw of CLT scoort vaak gunstig.",
        "<strong>Gevel en isolatie</strong>: het verschil tussen materialen is groter dan veel mensen denken.",
        "<strong>Installaties</strong>: ook warmtepompen, zonnepanelen en leidingwerk tellen mee.",
    ]), alt=True)}

  {section(head("Werkwijze", "Van tekening tot MPG") + steps([
        ("Intake", "We bespreken het gebouw, de planning en de tekeningen en gegevens die er zijn."),
        ("Berekening", "We zetten alle materialen en installaties in een erkend rekeninstrument."),
        ("Advies", "Zit u dicht bij de eis of erboven? Dan laten we zien welke keuzes de MPG verlagen."),
        ("Rapport", "U krijgt een rapport dat u direct bij de vergunning of bouwmelding kunt indienen."),
    ]))}

  {faq_section("Vragen over de MPG-berekening", MPG_FAQ, alt=True)}

  {cta("mpg")}'''

PAGINAS.append(dict(
    path="/mpg-berekening/", nav="mpg", og="/img/gww.jpg",
    crumbs=[("Home", "/"), ("MPG-berekening", "/mpg-berekening/")],
    title="MPG-berekening laten maken | In2Impact",
    desc="MPG-berekening voor nieuwbouwwoningen, kantoren en utiliteitsbouw, voor uw omgevingsvergunning of bouwmelding. Voor aannemers en ontwikkelaars.",
    service={"name": "MPG-berekening", "type": "Milieuprestatie Gebouwen (MPG) berekening",
             "audience": "Aannemers, ontwikkelaars, architecten, woningcorporaties en particulieren"},
    faq=MPG_FAQ, body=mpg_body))

# ==================================================================
# KOSTEN
# ==================================================================
KOSTEN_FAQ = [
    ("Wat kost een AERIUS-berekening?",
     f"Meestal {prijs('aerius_een_fase')} excl. btw voor één fase, en {prijs('aerius_bouw_gebruik')} voor bouw- én gebruiksfase. "
     f"Voor agrarische bedrijven is het {prijs('aerius_agrarisch')}, voor de bouwfase van infra {prijs('aerius_infra')}. "
     "Hoe groter het project en hoe meer bronnen en varianten, hoe hoger in de bandbreedte. Na een korte intake krijgt u een offerte op maat met een vaste prijs."),
    ("Wat kost een MKI-berekening?",
     f"Een MKI-berekening van één ontwerp kost meestal {prijs('mki_basis')} excl. btw. Voor een aanbesteding met meerdere varianten en een uitgebreide "
     f"onderbouwing is het {prijs('mki_tender')}. De omvang van het ontwerp bepaalt waar u binnen die bandbreedte uitkomt. Na de intake krijgt u een offerte op maat."),
    ("Wat kost een MPG-berekening?",
     f"Een MPG-berekening voor een woning of klein woningbouwproject kost meestal {prijs('mpg_woning')} excl. btw, voor een kantoor of utiliteitsgebouw {prijs('mpg_utiliteit')}. De prijs hangt af van de omvang van het gebouw en de beschikbare gegevens."),
    ("Is de prijs vast?",
     "Ja. Na de intake krijgt u een offerte op maat met een vaste prijs voor de afgesproken berekening. Alleen als het project onderweg wezenlijk verandert, overleggen we vooraf over meerwerk."),
    ("Hoe lang duurt een berekening?",
     "Een overzichtelijke berekening is meestal binnen enkele werkdagen klaar, zodra de gegevens compleet zijn. Bij tenders stemmen we de planning af op de inschrijfdatum."),
    ("Zijn de prijzen inclusief btw?",
     "Nee, alle genoemde prijzen zijn exclusief btw."),
]


def kosten_body():
    rows = [
        ("AERIUS-berekening, één fase", "Bijvoorbeeld alleen de aanleg van een zonnepark of de bouwfase van een klein plan.", "aerius_een_fase"),
        ("AERIUS-berekening, bouw- en gebruiksfase", "Bijvoorbeeld een woningbouwplan of bedrijfspand.", "aerius_bouw_gebruik"),
        ("AERIUS-berekening agrarisch", "Stal of bedrijfswijziging, vergunde en nieuwe situatie.", "aerius_agrarisch"),
        ("AERIUS-berekening infra", "Bouwfase van wegen, kades, bruggen of dijken, met werkvakken.", "aerius_infra"),
        ("MKI-berekening", "Eén ontwerp, met rapport.", "mki_basis"),
        ("MKI voor een aanbesteding", "Inclusief varianten en onderbouwing voor uw inschrijving.", "mki_tender"),
        ("MPG-berekening woning", "Eengezinswoning of klein woningbouwproject.", "mpg_woning"),
        ("MPG-berekening utiliteit", "Kantoor, school, winkel of bedrijfshal.", "mpg_utiliteit"),
    ]
    trs = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class=\"prijs\">{prijs(k)}</td></tr>" for a, b, k in rows)
    uur = prijs("uurtarief")
    return f'''{page_hero([("Home", "/"), ("Kosten", "/kosten/")], "Kosten", "Wat kost een AERIUS-, MKI- of MPG-berekening?",
    f"Een AERIUS-berekening kost meestal {prijs('aerius_een_fase')} voor één fase en {prijs('aerius_bouw_gebruik')} voor bouw- én gebruiksfase. Een MKI-berekening kost {prijs('mki_basis')}, een MPG-berekening voor een woning {prijs('mpg_woning')}. Alle bedragen zijn exclusief btw. Waar uw project binnen die bandbreedte valt, hangt af van de omvang van het werk. Na een korte intake krijgt u een offerte op maat met een vaste prijs.")}

  {section(head("Prijsindicatie", "Wat u ongeveer kwijt bent", "De bedragen hieronder zijn bandbreedtes, exclusief btw. De prijs hangt af van de omvang van het werk: het aantal bronnen of onderdelen, de fases en het aantal varianten. U krijgt altijd eerst een offerte op maat met een vaste prijs.") +
    f'<table class="price-table"><thead><tr><th>Berekening</th><th>Voorbeeld</th><th>Prijsindicatie</th></tr></thead><tbody>{trs}</tbody></table>' +
    f'<p class="note">Extra werk buiten de afspraak, zoals een nieuwe variant of een uitgebreide reactie op vragen van het bevoegd gezag, rekenen we tegen {uur} per uur excl. btw. Dat spreken we altijd vooraf met u af.</p>')}

  {two_col(
    head("Wat de prijs bepaalt", "Waar de prijs van afhangt") + checklist([
        "<strong>Aantal bronnen of onderdelen</strong>: meer machines, stallen of bouwdelen betekent meer rekenwerk.",
        "<strong>Fases</strong>: alleen de bouwfase, of ook de gebruiksfase.",
        "<strong>Varianten</strong>: elke extra variant of maatregel wordt apart doorgerekend.",
        "<strong>Gegevens</strong>: als gegevens nog ontbreken, maken we onderbouwde aannames.",
        "<strong>Vervolg</strong>: begeleiding richting de vergunning of het beantwoorden van vragen.",
    ]),
    head("Doorlooptijd", "Hoe snel u het rapport heeft") +
    "<p>U krijgt binnen één werkdag een reactie op uw aanvraag. Een overzichtelijke berekening is meestal binnen enkele werkdagen klaar, zodra de gegevens compleet zijn. Bij een tender stemmen we de planning af op de inschrijfdatum, met tussentijdse resultaten zodat u op tijd kunt bijsturen.</p>")}

  {section(head("Per dienst", "Meer over de berekeningen") + cards([
        ("AERIUS-berekening", "/aerius-berekening/", "Stikstofdepositie voor bouw- en gebruiksfase."),
        ("MKI-berekening", "/mki-berekening/", "Milieukosten van uw ontwerp, met varianten."),
        ("MPG-berekening", "/mpg-berekening/", "Milieuprestatie van uw gebouw voor de vergunning."),
    ]), alt=True)}

  {faq_section("Vragen over de kosten", KOSTEN_FAQ)}

  {cta()}'''


PAGINAS.append(dict(
    path="/kosten/", nav="kosten",
    crumbs=[("Home", "/"), ("Kosten", "/kosten/")],
    title="Kosten AERIUS-, MKI- en MPG-berekening | In2Impact",
    desc="Wat kost een AERIUS-, MKI- of MPG-berekening? Indicatieprijzen, wat de prijs bepaalt en doorlooptijden.",
    faq=KOSTEN_FAQ, body=kosten_body()))

# ==================================================================
# CONTACT
# ==================================================================
contact_body = f'''{page_hero([("Home", "/"), ("Contact", "/contact/")], "Contact", "Offerte aanvragen",
    "Beschrijf kort uw project. Binnen één werkdag laten we weten wat de mogelijkheden, de doorlooptijd en de kosten zijn. Bellen kan ook: voor AERIUS 06 20 59 53 39, voor MKI en MPG 06 83 90 45 17.")}

  <section class="contact-band" id="contact" aria-labelledby="contact-title">
    <div class="wrap">
      <div>
        <p class="kicker">Contactgegevens</p>
        <h2 id="contact-title" style="margin-top:12px">Vertel ons over uw project</h2>
        <span class="rule"></span>
        <p>Bedrijf of particulier: we denken graag mee. In2Impact is een ingenieursbureau uit Buitenpost en werkt voor projecten in heel Nederland.</p>
        <dl>
          <dt>E-mail</dt><dd><a href="mailto:{MAIL}" style="color:inherit">{MAIL}</a></dd>
          <dt>AERIUS</dt><dd><a href="tel:{TEL_AERIUS[1]}" style="color:inherit">{TEL_AERIUS[0]}</a></dd>
          <dt>MKI en MPG</dt><dd><a href="tel:{TEL_MKI[1]}" style="color:inherit">{TEL_MKI[0]}</a></dd>
          <dt>Adres</dt><dd>{ADRES}</dd>
          <dt>KvK</dt><dd>{KVK}</dd>
        </dl>
      </div>
      <form id="offerte" novalidate>
        <div class="row">
          <label for="f-naam">Naam<input id="f-naam" name="naam" autocomplete="name" required></label>
          <label for="f-org">Organisatie (optioneel)<input id="f-org" name="organisatie" autocomplete="organization"></label>
        </div>
        <div class="row">
          <label for="f-mail">E-mail<input id="f-mail" name="email" type="email" autocomplete="email" required></label>
          <label for="f-tel">Telefoon<input id="f-tel" name="telefoon" type="tel" autocomplete="tel"></label>
        </div>
        <label for="f-type">Ik heb interesse in
          <select id="f-type" name="berekening">
            <option value="AERIUS-berekening" data-k="aerius">AERIUS-berekening</option>
            <option value="MKI-berekening" data-k="mki">MKI-berekening</option>
            <option value="MPG-berekening" data-k="mpg">MPG-berekening</option>
            <option value="Meerdere berekeningen">Meerdere berekeningen</option>
            <option value="Weet ik nog niet, ik wil advies">Weet ik nog niet, ik wil advies</option>
          </select>
        </label>
        <label for="f-msg">Uw project<textarea id="f-msg" name="bericht" placeholder="Bijvoorbeeld: vervanging van 120 meter kademuur in Sneek, start voorjaar 2027."></textarea></label>
        <p style="font-size:.88rem">We gebruiken uw gegevens alleen om op uw aanvraag te reageren. Zie onze <a href="/privacy/">privacyverklaring</a>.</p>
        <button class="btn btn-green" type="submit">Verstuur aanvraag</button>
        <p class="form-status" id="f-status" role="status" hidden></p>
      </form>
    </div>
  </section>'''

PAGINAS.append(dict(
    path="/contact/", nav="contact",
    crumbs=[("Home", "/"), ("Contact", "/contact/")],
    title="Offerte aanvragen | In2Impact",
    desc="Vraag een offerte aan voor een AERIUS-, MKI- of MPG-berekening. Binnen één werkdag reactie, met een vaste prijs na intake.",
    scripts=["/assets/contact.js"], body=contact_body))

# ==================================================================
# PRIVACY
# ==================================================================
privacy_body = f'''{page_hero([("Home", "/"), ("Privacyverklaring", "/privacy/")], "Privacy", "Privacyverklaring",
    "In2Impact gaat zorgvuldig om met uw persoonsgegevens. Hieronder leest u welke gegevens we verwerken, waarom en hoe lang we ze bewaren.")}

  <section class="block">
    <div class="wrap prose">
      <p><em>Laatst bijgewerkt: 7 december 2026</em></p>

      <h2>Wie zijn wij</h2>
      <p>In2Impact, {ADRES}, ingeschreven bij de Kamer van Koophandel onder nummer {KVK}, is verantwoordelijk voor de verwerking van persoonsgegevens zoals beschreven in deze verklaring. Vragen? Mail naar <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h2>Welke gegevens we verwerken</h2>
      <p>Als u het contactformulier invult, ons mailt of belt, verwerken we de gegevens die u zelf geeft: uw naam, organisatie, e-mailadres, telefoonnummer en wat u over uw project vertelt. Werken we voor u, dan verwerken we daarnaast de gegevens die nodig zijn voor de opdracht en de facturering.</p>

      <h2>Waarom we die gegevens gebruiken</h2>
      <ul>
        <li>Om te reageren op uw vraag of offerteaanvraag (op uw verzoek, voorafgaand aan een overeenkomst).</li>
        <li>Om een opdracht uit te voeren en te factureren (uitvoering van de overeenkomst).</li>
        <li>Om te voldoen aan wettelijke verplichtingen, zoals de fiscale bewaarplicht.</li>
      </ul>
      <p>We verkopen uw gegevens niet en gebruiken ze niet voor andere doelen.</p>

      <h2>Hoe lang we gegevens bewaren</h2>
      <p>Aanvragen die niet tot een opdracht leiden, bewaren we maximaal twee jaar. Gegevens van opdrachten en facturen bewaren we zeven jaar, omdat de wet dat voorschrijft.</p>

      <h2>Met wie we gegevens delen</h2>
      <p>We delen gegevens alleen met partijen die we nodig hebben om onze dienst te leveren:</p>
      <ul>
        <li><strong>FormSubmit</strong> (formsubmit.co) stuurt de berichten uit het contactformulier door naar onze mailbox.</li>
        <li><strong>Microsoft</strong> (Outlook.com) levert onze e-mail.</li>
        <li><strong>GitHub</strong> host deze website en kan daarbij technische gegevens zoals uw IP-adres verwerken in serverlogboeken.</li>
      </ul>
      <p>Sommige van deze partijen kunnen gegevens buiten de Europese Unie verwerken. Zij doen dat op basis van de waarborgen die de Europese privacywetgeving daarvoor kent.</p>

      <h2>Cookies en statistieken</h2>
      <p>Deze website gebruikt geen cookies en geen bezoekersstatistieken. Lettertypen en afbeeldingen worden vanaf onze eigen website geladen.</p>

      <h2>Uw rechten</h2>
      <p>U kunt ons vragen welke gegevens we van u hebben, en die laten corrigeren of verwijderen. U kunt ook bezwaar maken tegen een verwerking of uw gegevens laten overdragen. Stuur uw verzoek naar <a href="mailto:{MAIL}">{MAIL}</a>. We reageren binnen een maand.</p>
      <p>Bent u het niet eens met hoe we met uw gegevens omgaan, dan kunt u een klacht indienen bij de <a href="https://www.autoriteitpersoonsgegevens.nl/">Autoriteit Persoonsgegevens</a>.</p>

      <h2>Beveiliging</h2>
      <p>We nemen passende maatregelen om uw gegevens te beschermen, zoals een versleutelde verbinding met deze website en beveiligde accounts.</p>
    </div>
  </section>'''

PAGINAS.append(dict(
    path="/privacy/", nav=None,
    crumbs=[("Home", "/"), ("Privacyverklaring", "/privacy/")],
    title="Privacyverklaring | In2Impact",
    desc="Hoe In2Impact omgaat met uw persoonsgegevens: welke gegevens, waarvoor, hoe lang en wat uw rechten zijn.",
    body=privacy_body))

# ==================================================================
# 404
# ==================================================================
PAGINAS.append(dict(
    path="/404.html", file="/404.html", nav=None, noindex=True,
    title="Pagina niet gevonden | In2Impact",
    desc="Deze pagina bestaat niet (meer).",
    body=page_hero([("Home", "/"), ("Niet gevonden", "/404.html")], "404", "Deze pagina bestaat niet (meer)",
        'Misschien zoekt u een van deze pagina\'s: <a href="/aerius-berekening/">AERIUS-berekening</a>, '
        '<a href="/mki-berekening/">MKI-berekening</a>, <a href="/mpg-berekening/">MPG-berekening</a>, '
        '<a href="/kosten/">kosten</a> of <a href="/contact/">contact</a>.')))
