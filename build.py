#!/usr/bin/env python3
"""Bouwt de statische site van mariannevanleeuwen.com.

Gebruik:
  python3 build.py            -> dist/     (nette URL's: /groene-revolutie/)
  python3 build.py --preview  -> preview/  (links eindigen op index.html, werkt overal)
  python3 build.py --render   -> public/   (voor Render: redirects staan in render.yaml)
"""
import html, re, sys, shutil, math
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
PREVIEW = "--preview" in sys.argv
# --render: bouwt in public/ zonder doorstuurpagina's; Render doet die redirects zelf (zie render.yaml)
RENDER = "--render" in sys.argv
OUT = ROOT / ("preview" if PREVIEW else "public" if RENDER else "dist")
SITE_URL = "https://mariannevanleeuwen.com"
SITE_NAME = "Marianne van Leeuwen"
TAGLINE = "Groeikracht voor wereldverbeteraars. Strategie, communicatie en slimme organisatie voor goeie groei."

CATS = {  # volgorde = volgorde op de site
    "duurzaamheid": "Duurzaamheid",
    "data": "Data",
    "innovatie": "Innovatie",
    "samenleving": "Samenleving",
}
# Onderwerpen die naar een andere site van Marianne verwijzen
EXTERN = [
    ("Long Covid", "https://solongcovid.nl/", "So long Covid",
     "Over mijn reis om van Long Covid af te komen, en wat ik leer uit het Duitstalige gebied."),
]
MAANDEN = ["januari", "februari", "maart", "april", "mei", "juni", "juli",
           "augustus", "september", "oktober", "november", "december"]

# ---------------------------------------------------------------- content
INTRO = ("Deze site een verzamelplek voor alles wat ik interessant vind. Ik lees, kijk en hoor "
         "elke dag van alles door elkaar. Over duurzaamheid, over data, over fietsen, over innovatie, "
         "over ondernemen. Dat komt allemaal hier terecht. Het schrijven is helpt me om alles beter "
         "vast te leggen en te onthouden. En wie weet brengt het af en toe iemand op een idee.")

OVER_MIJ = """
<p class="lead">Op deze website vind je wat me interesseert en waar ik me mee bezig houd. Ik heb meer dan 30 jaar gewerkt aan innovatie, nu probeer ik mijn kennis daarvan in te zetten voor een betere wereld. Dat is hard nodig, want de planeet verandert sneller dan wij.</p>
<p>Veranderen en vernieuwen geeft mij energie, daar zet ik graag mijn schouders onder. Als ‘serial entrepreneur’ zie ik overal kansen. En het mooie is: we hebben eigenlijk alle oplossingen al, we moeten het alleen nog gaan doen. Daarvoor is creativiteit nodig; je moet je een toekomst kunnen voorstellen die anders is. Maar 1 ding is zeker, het is altijd een betere toekomst dan wanneer we gewoon doorgaan op de huidige weg.</p>
<p>Gelukkig zien veel mensen dit al. Ze horen bij de Onderstroom: een krachtige beweging die bestaat uit mensen die de goede kant op willen: doeners die gewoon iets opzetten, organisaties die ergens voor staan. Die groep is al groter dan je denkt. Maar die kan nog veel groter - en daar zet ik me graag voor in.</p>
<p>Veel grote bedrijven doen nu alsof duurzaamheid niet meer bestaat. Daar kan ik niets mee. Ik heb ethiek gestudeerd, dus ik hou van mensen met een rechte rug. Ik heb jarenlang geprobeerd om van halfbakken voornemens toch iets serieus te maken. Dat doe ik niet meer. Echte impact maak je alleen als je er echt in gelooft. Als je morele basis niet goed is, dan wordt het nooit wat.</p>
<p>Als fanatiek fietser probeer ik ook het wielrennen te verduurzamen. Fietsen is op zich heel duurzaam, maar de sport zelf is dat allerminst, met wedstrijden over de hele wereld en enorme evenementen die moeten worden op- en afgebouwd. Ondertussen begint het peloton behoorlijk last te krijgen van extreem weer; de gemiddelde temperatuur tijdens de Tour de France is in de afgelopen 20 jaar al 10 graden (!) gestegen. Fietsen in 40 graden is geen uitzondering meer. Maar gezond is het niet. Als voorzitter van Cycling4Climate probeer ik mensen niet alleen bewust te maken van klimaatverandering, maar ook tot actie aan te zetten.</p>
<p>Ik woon in Hoog Soeren met mijn man, middenin de prachtige natuur van de Kroondomeinen. Daar genieten we elke dag van. Maar ik leer ook steeds meer over de staat van de natuur - en die is bedroevend. Zelfs deze mooie bossen staan er echt slecht voor. De grond is hier al bijna net zo zuur als cola.</p>
<p>Hiervoor woonde ik in Durgerdam, in veenweidegebied. Ook daar leerde ik anders te kijken naar het landschap. In de groene weides leeft bijna niets. En de inklinking gaat er hard, wel een meter per 100 jaar, in de afgelopen droge zomers zelfs dubbel zo veel. En dat terwijl de zeespiegel juist versneld stijgt. Vernatten van het gebied zou het best zijn, dat stopt de inklinking en ook de enorme uitstoot van CO2. Maar dan kunnen er geen koeien meer in de wei staan. Ook ik ben opgegroeid met het romantische beeld van groene weides en zwart witte koeien. Maar in Waterland zag ik dat dit leidt tot inklinking, overbemesting, met veel te voedselrijke bodem en grondwater tot gevolg. Ook daar moet het anders.</p>
<p>Ik zie zo veel kansen voor het opbouwen van een nieuwe duurzame en eerlijke maatschappij. In Nederland zitten we nog veel te veel vast in het idee dat verduurzaming geld kost, maar inmiddels is wel duidelijk dat niets doen pas écht duur is.</p>
<p>Veel mensen vinden verandering moeilijk, maar ik hou er echt van. En waar ik ook écht van houd? Natuur. Ik vind het heerlijk om in de natuur te wandelen of te fietsen. In Japan noemen ze dat bosbaden, ik snap wel waarom. Helaas hebben we er in Nederland nog veel te weinig natuur, maar ik vecht voor elke boom, want de natuur is de oplossing voor al onze problemen. Het is mooi om te zien hoe snel natuur zich kan herstellen als we stoppen met de afbraak. Dus als er 1 ding is dat ik wil meegeven is het de liefde voor de natuur om ons heen. De liefde voor dieren, voor de vernuftigheid waarmee alles in elkaar zit, de schoonheid en de rust. Veel mensen zien in hun dagelijkse leven helaas heel weinig natuur. Ik denk dat ze andere keuzes zouden maken als ze natuur weer van dichtbij zouden beleven. Hou je van de natuur, dan wil je redden wat er te redden valt. De keizerpinguïns die nu met hun ei op hun voeten in het water staan, waardoor hun jonkies verdrinken, de grutto-kuikens die weggemaaid worden voordat ze kunnen vliegen, de bijen die sterven aan de pesticiden. Het moet anders en het kán anders. Aan de slag!</p>
"""

SEARCH_META = '<meta name="claude:search" content="Persoonlijke blogwebsite van Marianne van Leeuwen met haar aanbod als strategie- en communicatiepartner voor wereldverbeteraars en artikelen over duurzaamheid, data, innovatie en samenleving. Grote rode vlakken met Georgia-koppen, artikelen als lijst met grote titels, onderwerpenarchief, over-mij en contactpagina. Een statische herbouw van een WordPress-blog.">\n'
EMAIL = "hello@mariannevanleeuwen.com"
PHONE = "06-24254811"
PHONE_TEL = "+31624254811"


def load_posts():
    posts = []
    for f in sorted((ROOT / "content/posts").glob("*.html")):
        head, body = f.read_text(encoding="utf-8").split("\n---\n", 1)
        meta = dict(l.split(": ", 1) for l in head.strip().splitlines())
        d = meta["date"]
        dt = datetime.fromisoformat(d if "T" in d else d + "T12:00")
        # 'sort' (optioneel) bepaalt de plek in de lijst, los van de getoonde datum
        so = meta.get("sort", d)
        sort_dt = datetime.fromisoformat(so if "T" in so else so + "T12:00")
        text = re.sub(r"<[^>]+>", " ", body)
        words = len(text.split())
        first_p = re.search(r"<p[^>]*>(.*?)</p>", body, re.S).group(1)
        excerpt = html.unescape(re.sub(r"<[^>]+>", "", first_p)).strip()
        if len(excerpt) > 230:
            excerpt = excerpt[:230].rsplit(" ", 1)[0].rstrip(",;:") + "…"
        m = re.match(r"(.+?[.!?…])(\s|$)", excerpt)
        lead = m.group(1) if m and len(m.group(1)) > 25 else excerpt
        posts.append(dict(sort=sort_dt, lead=lead, slug=f.stem, title=meta["title"], date=dt, cat=meta["cat"],
                          body=body.strip(), minutes=max(1, math.ceil(words / 220)),
                          excerpt=excerpt))
    posts.sort(key=lambda p: p["sort"], reverse=True)
    return posts


# ---------------------------------------------------------------- helpers
QUOTE = "We hebben eigenlijk alle oplossingen al, we moeten het alleen nog gaan doen."


def nl_date(dt):
    return f"{dt.day} {MAANDEN[dt.month - 1]} {dt.year}"


class Page:
    """Houdt bij hoe diep een pagina zit, zodat alle links relatief zijn."""
    def __init__(self, path):
        self.path = path.strip("/")
        self.depth = 0 if not self.path else self.path.count("/") + 1

    def url(self, target):
        target = target.strip("/")
        prefix = "../" * self.depth
        if not target:
            return (prefix or "./") + ("index.html" if PREVIEW else "")
        return prefix + target + ("/index.html" if PREVIEW else "/")

    def asset(self, name):
        return "../" * self.depth + name


NAV = [("over-mij", "Over mij"), ("onderwerpen", "Onderwerpen"), ("contact", "Contact")]
e = html.escape


def topbar(pg):
    links = "".join(f'<a href="{pg.url(t)}">{l}</a>' for t, l in NAV)
    return (f'<nav class="nav" aria-label="Hoofdmenu"><a class="brand" href="{pg.url("")}">{SITE_NAME}</a>'
            f'<div class="links">{links}</div></nav>')


def layout(pg, title, head_band, body, *, description=TAGLINE, canonical="", home=False):
    full_title = SITE_NAME if not title else f"{title} · {SITE_NAME}"
    canon = f"{SITE_URL}/{canonical.strip('/') + '/' if canonical else ''}"
    cats = "".join(f'<a href="{pg.url("category/" + s)}">{n}</a>' for s, n in CATS.items())
    cats += "".join(f'<a href="{u}">{n} ↗</a>' for n, u, _, _ in EXTERN)
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
{SEARCH_META if PREVIEW else ""}<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title or SITE_NAME)}">
<meta property="og:description" content="{e(description)}">
<meta name="theme-color" content="#EA3333">
<link rel="icon" href="{pg.asset('favicon.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{pg.asset('style.css')}">
</head>
<body>
<header class="band red {'hero' if home else 'page-head'}">
{topbar(pg)}
{head_band}
</header>
<main>
{body}
</main>
<footer class="band red foot">
<p>Groeikracht voor wereldverbeteraars. Strategie, communicatie en slimme organisatie voor goeie groei.</p>
<div class="links">{cats}</div>
</footer>
</body>
</html>
"""


def row(pg, p, show_cat=True):
    meta = " · ".join(([CATS[p["cat"]]] if show_cat else []) + [nl_date(p["date"]), f'{p["minutes"]} min'])
    return (f'<a class="row" href="{pg.url(p["slug"])}"><h3 class="row-title">{e(p["title"])}</h3>'
            f'<p class="row-lead">{e(p["lead"])}</p><p class="meta">{meta}</p></a>')


def listband(pg, label, items, show_cat=True, tone="white", more=None):
    m = f'<p class="more-wrap pad"><a class="more" href="{more[0]}">{more[1]}</a></p>' if more else ""
    return (f'<section class="band {tone} list"><h2 class="label">{label}</h2>'
            + "".join(row(pg, p, show_cat) for p in items) + m + "</section>")


def externband(tone="soft"):
    out = ""
    for n, u, t, d in EXTERN:
        out += (f'<section class="band {tone} list"><h2 class="label">{n}</h2>'
                f'<a class="row" href="{u}"><h3 class="row-title">{t}</h3><p class="row-lead">{d}</p>'
                f'<p class="meta">{u.split("//")[1].strip("/")} ↗</p></a></section>')
    return out


def write(path, content):
    target = OUT / path / "index.html" if path else OUT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def redirect(old, new):
    if RENDER:
        return  # op Render: 301-redirect via render.yaml
    pg = Page(old)
    href = pg.url(new)
    write(old, f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Doorsturen…</title>'
               f'<link rel="canonical" href="{SITE_URL}/{new + "/" if new else ""}"><meta http-equiv="refresh" content="0; url={href}">'
               f'</head><body><a href="{href}">Ga verder</a></body></html>')


# ---------------------------------------------------------------- pages
def build():
    if RENDER and OUT.exists():
        shutil.rmtree(OUT)  # op Render altijd schoon beginnen
    OUT.mkdir(parents=True, exist_ok=True)  # overschrijft bestaande bestanden
    shutil.copy(ROOT / "assets/style.css", OUT / "style.css")
    shutil.copy(ROOT / "assets/favicon.svg", OUT / "favicon.svg")
    posts = load_posts()

    # Home: profiel
    pg = Page("")
    contact = pg.url("contact")
    hero = f"""<div class="hero-in">
<h1 class="hero-title">Groeikracht voor wereldverbeteraars</h1>
<p class="hero-lead">Strategie, communicatie en slimme organisatie voor goede groei.</p>
<p class="more-wrap"><a class="more" href="{contact}">Plan een koffie</a></p>
</div>"""
    helpen = [
        ("Strategie", "Waar wil je naartoe, en wat is de slimste route?"),
        ("Communicatie", "Een verhaal dat mensen raakt en in beweging brengt, zodat je kan groeien in bereik en impact."),
        ("Organisatie", "Een organisatie die groei aankan. Ik zet automatisering slim in, zodat iedereen makkelijk en snel kan samenwerken."),
    ]
    goed = [
        "Collectieve voorzieningen, zodat we samen meer hebben en ieder voor zich minder nodig heeft",
        "Aandacht voor de natuur en voor elkaar",
        "Duurzame businessmodellen die waarde toevoegen in plaats van uitputten",
    ]
    hoe = [
        ("Inspirator", "die je helpt om je verhaal helder te krijgen"),
        ("Sparring partner", "die meekijkt naar waar je staat en wat er nodig is"),
        ("Bouwer van tooling", "die je nodig hebt om goed te groeien"),
        ("Reviewer", "van wat je al hebt staan"),
    ]
    cols = "".join(f'<div class="col"><h3>{t}</h3><p>{d}</p></div>' for t, d in helpen)
    goodlist = "".join(f"<li>{g}</li>" for g in goed)
    hoerows = "".join(f'<div class="row"><h3 class="row-title">Als {t.lower() if t != "Sparring partner" else "sparring partner"}</h3><p class="row-lead">{d}</p></div>' for t, d in hoe)
    duurzaam = [p for p in posts if p["cat"] == "duurzaamheid"]
    overig = [p for p in posts if p["cat"] != "duurzaamheid"]
    body = f"""<section class="band soft has-quote">
<p class="quote">Ik ben goed in dingen groter maken. Maar niet alles verdient het om te groeien.</p>
<p class="about-2">Te lang betekende groei vooral méér: meer spullen, meer fossiel, meer winst ten koste van mens en natuur. Daar werk ik niet meer aan mee. Ik zet me in voor de onderstroom: de mensen, ondernemers en initiatieven die laten zien hoe het anders kan. Daar ligt de toekomst, en die hebben we nodig.</p>
</section>
<section class="band white block">
<h2 class="label">Waar ik mee help</h2>
<div class="cols">{cols}</div>
</section>
<section class="band soft block">
<h2 class="label">Goede groei is voor mij</h2>
<ul class="big-list">{goodlist}</ul>
</section>
<section class="band white list">
<h2 class="label">Bouw jij ook aan een betere wereld? Dan bouw ik graag met je mee.</h2>
{hoerows}
</section>
<section class="band red has-quote">
<p class="quote">Meer weten? Plan een koffie, of (als je een fietser bent) een fietstochtje!</p>
<p class="more-wrap"><a class="more" href="{contact}">Neem contact op</a></p>
</section>
{listband(pg, "Wat ik schrijf over duurzaamheid", duurzaam, show_cat=False)}
{listband(pg, "En over data, innovatie en samenleving", overig, more=(pg.url('onderwerpen'), 'Alle onderwerpen'))}
{externband()}"""
    write("", layout(pg, "", hero, body, home=True))

    # Artikelen (volgend = het eerstvolgende oudere stuk, bij het oudste: het nieuwste)
    for i, p in enumerate(posts):
        pg = Page(p["slug"])
        nxt = posts[(i + 1) % len(posts)]
        head = f"""<div class="page-head-in">
<p class="label"><a href="{pg.url('category/' + p['cat'])}">{CATS[p['cat']]}</a></p>
<h1 class="hero-title">{e(p['title'])}</h1>
<p class="meta">{nl_date(p['date'])} · {p['minutes']} min lezen</p>
</div>"""
        body = f"""<article class="band white"><div class="prose">
{p['body']}
<p class="sign">— Marianne · <a href="mailto:{EMAIL}?subject={e(p['title'])}">reageer per mail</a></p>
</div></article>
<a class="band soft next" href="{pg.url(nxt['slug'])}">
<p class="label">Volgend verhaal</p>
<p class="next-title">{e(nxt['title'])}</p>
</a>"""
        write(p["slug"], layout(pg, p["title"], head, body, description=p["excerpt"], canonical=p["slug"]))

    # Over mij
    pg = Page("over-mij")
    head = '<div class="page-head-in"><p class="label">Over mij</p><h1 class="hero-title">Hi, ik ben Marianne van Leeuwen</h1></div>'
    body = f"""<article class="band white"><div class="prose">{OVER_MIJ}</div></article>
<section class="band soft has-quote">
<p class="label">Contact</p>
<p class="quote quote--small">Zin om te sparren over circulaire businessmodellen, data of duurzaam wielrennen?</p>
<p class="more-wrap"><a class="more" href="{pg.url('contact')}">Neem contact op</a></p>
</section>"""
    write("over-mij", layout(pg, "Over mij", head, body, canonical="over-mij",
                             description="Marianne van Leeuwen zet ruim 30 jaar ervaring met innovatie in voor een betere wereld en voor de Onderstroom."))
    redirect("example-page", "over-mij")

    # Onderwerpen
    pg = Page("onderwerpen")
    head = '<div class="page-head-in"><p class="label">Archief</p><h1 class="hero-title">Onderwerpen</h1></div>'
    body = "".join(listband(pg, f'<a href="{pg.url("category/" + s)}">{n}</a>',
                            [p for p in posts if p["cat"] == s], show_cat=False)
                   for s, n in CATS.items()) + externband("white")
    write("onderwerpen", layout(pg, "Onderwerpen", head, body, canonical="onderwerpen"))

    # Categorieën: zelfde URL's als WordPress
    for s, n in CATS.items():
        pg = Page("category/" + s)
        items = [p for p in posts if p["cat"] == s]
        head = (f'<div class="page-head-in"><p class="label"><a href="{pg.url("onderwerpen")}">Onderwerp</a></p>'
                f'<h1 class="hero-title">{n}</h1><p class="meta">{len(items)} artikel{"en" if len(items) != 1 else ""}</p></div>')
        body = listband(pg, "Artikelen", items, show_cat=False, more=(pg.url("onderwerpen"), "Alle onderwerpen"))
        write("category/" + s, layout(pg, n, head, body, canonical="category/" + s))
    redirect("category/uncategorized", "onderwerpen")
    # Verwijderde pagina's: oude links sturen door
    redirect("category/fietsen", "onderwerpen")
    redirect("iedereen-op-de-fiets", "")
    redirect("category/ondernemen", "onderwerpen")
    redirect("groene-revolutie", "")

    # Contact
    pg = Page("contact")
    head = '<div class="page-head-in"><p class="label">Contact</p><h1 class="hero-title">Koffie? Fietstochtje kan ook</h1></div>'
    body = f"""<section class="band white text-block">
<p class="about-1">Je kan me bereiken via <a class="more" href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="about-2">of telefoonnummer <a class="more" href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</section>"""
    write("contact", layout(pg, "Contact", head, body, canonical="contact"))

    # 404 + sitemap
    pg = Page("")
    head = '<div class="page-head-in"><p class="label">404</p><h1 class="hero-title">Deze pagina bestaat niet (meer)</h1></div>'
    body = '<section class="band white text-block"><p class="about-2">Kijk bij de <a class="more" href="/onderwerpen/">onderwerpen</a> of ga naar de <a class="more" href="/">homepage</a>.</p></section>'
    (OUT / "404.html").write_text(layout(Page(""), "Pagina niet gevonden", head, body).replace('href="style.css"', 'href="/style.css"').replace('href="favicon.svg"', 'href="/favicon.svg"'), encoding="utf-8")
    urls = ["", "over-mij", "onderwerpen", "contact"] + [p["slug"] for p in posts] + ["category/" + s for s in CATS]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE_URL}/{u + '/' if u else ''}</loc></url>\n" for u in urls)
        + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"Klaar: {len(posts)} artikelen → {OUT}")


if __name__ == "__main__":
    build()
