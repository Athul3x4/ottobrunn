#!/usr/bin/env python3
"""Builds every page, sitemap.xml and 404.html from tools/content.py. No dependencies."""
import datetime, hashlib, html, json, pathlib, re, urllib.parse
from content import *
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = html.escape
TINT = ["t-green", "t-gold", "t-red"]
ICONS = {
 "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h4v-6h4v6h4a1 1 0 0 0 1-1V9.5"/>',
 "book": '<path d="M4 19.5V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2.5"/><path d="M4 19.5A2 2 0 0 0 6 22h13"/><path d="M9 7h6"/>',
 "doc": '<path d="M12 5v14M5 12h14"/><rect x="2.5" y="2.5" width="19" height="19" rx="5"/>',
 "paw": '<ellipse cx="6" cy="11" rx="1.7" ry="2.3"/><ellipse cx="10" cy="6.5" rx="1.7" ry="2.5"/><ellipse cx="14.500" cy="6.500" rx="1.700" ry="2.500"/><ellipse cx="18.500" cy="11" rx="1.700" ry="2.300"/><path d="M12.200 12c-2.700 0-5.200 3-5.200 5.500 0 3 3 2.500 5.200 2.500s5.300.5 5.300-2.500c0-2.500-2.600-5.500-5.300-5.500z"/>',
 "list": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.300-4.300"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
 "people": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M16 4.300a4 4 0 0 1 0 7.400M18.500 14.500A7 7 0 0 1 22 21"/>',
 "tool": '<path d="M14.700 6.300a4 4 0 0 0-5.400 5.200L3 17.800V21h3.200l6.300-6.300a4 4 0 0 0 5.200-5.400L15 12l-3-3z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "phone": '<path d="M22 16.900v3a2 2 0 0 1-2.200 2 19.800 19.800 0 0 1-8.600-3.100 19.500 19.500 0 0 1-6-6A19.800 19.800 0 0 1 2.100 4.200 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.1.900.4 1.800.7 2.700a2 2 0 0 1-.5 2.100L8 9.800a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.5c.9.300 1.800.6 2.700.7a2 2 0 0 1 1.700 2z"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.300 15.300 0 0 1 4 10 15.300 15.300 0 0 1-4 10 15.300 15.300 0 0 1-4-10 15.300 15.300 0 0 1 4-10z"/>',
 "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "moon": '<path d="M21 12.800A9 9 0 1 1 11.200 3a7 7 0 0 0 9.800 9.800z"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M2 12h2M20 12h2M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400"/>',
}
def ico(n, cls=""): return f'<svg class="i {cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def tel(p): 
    d = re.sub(r"\D", "", p)
    return "+49" + d[1:]
def nice(p): 
    return p
def row(r, mapit=True):
    name, addr, phone, web, note = r
    a = ""
    if phone: a += f'<a class="act" href="tel:{tel(phone)}" aria-label="Call {e(name)}">{ico("phone")}</a>'
    if re.search(r"\b\d{5} |Riemerling", addr):
        q = urllib.parse.quote_plus(f"{name}, {addr}")
        a += f'<a class="act" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener" aria-label="Map: {e(name)}">{ico("pin")}</a>'
    if web.startswith("mailto:"): a += f'<a class="act" href="{e(web)}" aria-label="Email {e(name)}">{ico("mail")}</a>'
    elif web: a += f'<a class="act" href="{e(web)}" target="_blank" rel="noopener" aria-label="Website: {e(name)}">{ico("globe")}</a>'
    shown = addr.replace(", " + O, "")
    return (f'<li class="row"><div class="body"><h3>{e(name)}</h3><p>{e(shown)}'
            + (f' · <span class="tel">{e(phone)}</span>' if phone else "") + "</p>"
            + (f'<p class="rnote">{e(note)}</p>' if note else "") + f'</div><div class="actions">{a}</div></li>')
def card(i, id_, emoji, title, body, sub="", count=None, open_=False, num=None):
    badge = f'<span class="emoji {TINT[i%3]}" aria-hidden="true">{num or emoji}</span>'
    c = f'<span class="count">{count}</span>' if count else ""
    s = f"<small>{e(sub)}</small>" if sub else ""
    return (f'<div class="tl-item"><span class="tl-node" aria-hidden="true"></span><details class="card" id="{id_}"{" open" if open_ else ""}>'
            f'<summary><span class="sum">{badge}<span class="ttl"><h2>{e(title)}</h2>{s}</span>{c}{ico("chev","chev")}</span></summary>{body}</details></div>')
def ul(pts): return '<ul class="pts">' + "".join(f"<li>{p}</li>" for p in pts) + "</ul>"
def rows(rs): return '<ul class="rows">' + "".join(row(r) for r in rs) + "</ul>"
def search(id_, label): return (f'<div class="finder" data-find="{id_}"><label class="search"><span class="sr-only">{label}</span>{ico("list")}'
    f'<input type="search" placeholder="{label}" autocomplete="off" enterkeyhint="search"></label></div>')
def tools(id_): return f'<div class="tools" data-for="{id_}"><span class="found" role="status"></span><button type="button" class="linkbtn">Expand all</button></div>'

TABS = [("home","home","Home"),("guide","book","New here"),("doctors","doc","Doctors"),("dogs","paw","Dogs"),("directory","list","Directory")]
tabs = "".join(f'<a href="#{i}" data-tab="{i}">{ico(c)}<span>{t}</span></a>' for i,c,t in TABS)
bottom = "".join(f'<a href="#{i}" data-tab="{i}"><span class="ico">{ico(c)}</span><span>{t}</span></a>' for i,c,t in TABS)
def tile(href, icon, tint, title, text): return (f'<a class="card tile" href="{href}"><span class="badge-ico {tint}">{ico(icon)}</span><span><h2>{title}</h2><p>{text}</p></span>{ico("arrow","arrow")}</a>')

ndoc = len({r[2] or r[0] for c in DOCTORS if c[0] != "pharmacy" for r in c[4]})
npharm = len(next(c for c in DOCTORS if c[0]=="pharmacy")[4])
nstore = len(DIRECTORY[0][4])
guide = "".join(card(i,g[0],g[1],g[2],ul(g[3])) for i,g in enumerate(GUIDE))
docs = "".join(card(i,d[0],d[1],d[2],rows(d[4]),d[3],len(d[4])) for i,d in enumerate(DOCTORS))
dogs = "".join(card(i,d[0],"",d[1],ul(d[2]),num=i+1,open_=i==0) for i,d in enumerate(DOGS))
dogs2 = card(0,"vets","🐾","Vets",rows(VETS),"Tierärzte",len(VETS)) + card(1,"dog-help","🦮","Shelter, dog schools and grooming",rows(DOGHELP),"",len(DOGHELP))
dirs = "".join(card(i,d[0],d[1],d[2],rows(d[4]),d[3],len(d[4])) for i,d in enumerate(DIRECTORY))
checks = "".join(f'<li><label><input type="checkbox" data-k="{i}"><span><b>{e(a)}</b><small>{e(b)}</small></span></label></li>' for i,(a,b) in enumerate(CHECKLIST))
ver = hashlib.md5(b"".join((ROOT/f).read_bytes() for f in ("style.css","app.js"))).hexdigest()[:8]
sprite = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k,v in ICONS.items())
DISC = "This is a private community site. It is <strong>not officially run by or affiliated with Gemeinde Ottobrunn</strong>."

sections = f'''<section class="page" id="home">
<div class="scene" aria-hidden="true"></div>
<div class="wrap">
<div class="hero"><div class="accent"></div><p class="hello">Servus and welcome</p>
<h1>Hello, expats of Ottobrunn!</h1>
<p class="lead">New here or long settled, you’re among friends.</p>
<div class="heroact"><a class="btn primary" href="#guide">First steps</a><a class="btn ghost" href="#directory">Directory</a></div></div>
<div class="tiles">
{tile("#guide","book","t-green","Newcomer guide","Registration, permits, driving, childcare and everyday rules.")}
{tile("#doctors","doc","t-red","Doctors",f"{ndoc} practices by specialty, plus {npharm} pharmacies.")}
{tile("#stores","tool","t-gold","Hardware stores",f"{nstore} places for tools, paint and plants, nearest first.")}
{tile("#dogs","paw","t-green","Getting a dog","Seven steps, from your landlord to dog tax.")}
{tile("#community","globe","t-gold","Expat community","International groups and associations in and around Munich.")}
{tile("#clubs","people","t-red","Clubs","Sport, dance and volunteering. A good way to meet people.")}
{tile("/mch/","people","t-green","Cyclists &amp; hikers","Join Munich Cyclists &amp; Hikers for trips and plans.")}
{tile(WASTE,"cal","t-gold","Waste calendar","Pick your street and see which bin goes out next.")}
</div>
<div id="soon"><h2 class="label">Coming up</h2>
<ul class="card news"><li data-until="2027-03-31"><time datetime="2027-01-11">11 Jan</time><span><b>Childcare registration opens</b> for 2027/28. It closes on 31 March. <a href="#children">How to register</a></span></li>
<li data-until="2027-01-31"><time datetime="2027-01-11">11 Jan</time><span><b>Driving licence office:</b> visits by appointment only from this date. <a href="#driving">What to know</a></span></li>
<li data-until="2027-01-15"><time datetime="2027-01-15">15 Jan</time><span><b>Dog tax is due.</b> <a href="#dog-5">Rates and registration</a></span></li></ul></div>
<h2 class="label">Emergency numbers</h2>
<div class="sos"><a class="card" href="tel:112"><span class="num">112</span><span>Ambulance and fire, life-threatening</span></a>
<a class="card" href="tel:110"><span class="num">110</span><span>Police</span></a>
<a class="card" href="tel:116117"><span class="num">116 117</span><span>Doctor on call when practices are closed</span></a>
<a class="card" href="tel:+498919240"><span class="num">089 19240</span><span>Poison emergency line, Munich</span></a></div>
</div></section>

<section class="page" id="guide"><div class="wrap">
<div class="page-head"><h1>Newcomer guide</h1><p class="lead">What to do first, and how things work here.</p></div>
<div class="card check"><div class="chead"><h2>Your first month</h2><span id="done" role="status"></span></div><ul>{checks}</ul><p class="note">Ticks are saved only on this device.</p></div>
{tools("guide")}<div class="acc timeline">{guide}</div>
<p class="note">Rules change. This is general information, not legal advice. Check with the office before you rely on it.</p>
</div></section>

<section class="page" id="doctors"><div class="wrap">
<div class="page-head"><h1>Doctors in Ottobrunn</h1><p class="lead">Sorted by specialty. Listings are not recommendations.</p></div>
<div class="card urgent"><p><b>Life-threatening?</b> Call <a href="tel:112">112</a>.</p><p><b>Urgent, but practices are closed?</b> Call <a href="tel:116117">116 117</a> or check <a href="https://www.116117.de/">116117.de</a>.</p><p><b>Hospital with an emergency department nearby:</b> München Klinik Neuperlach, Oskar-Maria-Graf-Ring 51, <a href="tel:+498967940">089 6794-0</a>.</p></div>
{search("doctors","Search by name, specialty or street")}{tools("doctors")}
<div class="acc timeline">{docs}</div><p class="card none" hidden>Nothing found. Try another word, or call 116 117 for help finding a doctor.</p>
<p class="note">Collected from the town’s address list and public phone directories, {CHECKED}. Some practices are just over the border in Riemerling. Call ahead: practices move, close and change hours.</p>
</div></section>

<section class="page" id="dogs"><div class="wrap">
<div class="page-head"><h1>Getting a dog in Ottobrunn</h1><p class="lead">Seven steps, in the order that saves you trouble.</p></div>
{tools("dogs")}<div class="acc timeline">{dogs}</div>
<h2 class="label">Local help</h2><div class="acc timeline">{dogs2}</div>
<p class="note">Tax rates are from the town’s bylaw of 1 January 2022, the version online on {CHECKED}. Confirm with the town hall.</p>
</div></section>

<section class="page" id="directory"><div class="wrap">
<div class="page-head"><h1>Directory</h1><p class="lead">Stores, expat groups, clubs, culture and offices in and around Ottobrunn.</p></div>
{search("directory","Search stores, groups and offices")}{tools("directory")}
<div class="acc timeline">{dirs}</div><p class="card none" hidden>Nothing found. Try another word.</p>
<p class="note">Listings are not recommendations. Distances are approximate. Opening hours can change, so check before you go. Last checked {CHECKED}.</p>
</div></section>'''

SITE = "https://ottobrunn.in"
# id: (title, description)
META = {
 "home": ("New in Ottobrunn? A community guide (unofficial)", "Moving to Ottobrunn near Munich? First steps, doctors by specialty, hardware stores, a dog owner’s guide, clubs and expat groups. Unofficial community guide."),
 "guide": ("Moving to Ottobrunn: a guide for newcomers", "Your first weeks in Ottobrunn: address registration, residence permits, health insurance, driving licence, childcare, quiet hours and waste."),
 "doctors": ("Doctors in Ottobrunn by specialty, dentists and pharmacies", f"{ndoc} practices in Ottobrunn by specialty: family doctors, children’s doctors, dentists, eye doctors and more, plus pharmacies. Phone numbers and maps."),
 "dogs": ("Getting a dog in Ottobrunn: dog tax, rules and vets", "How to get a dog in Ottobrunn: landlord permission, Bavarian breed rules, bringing a dog from abroad, dog tax rates, vets and dog schools."),
 "directory": ("Ottobrunn directory: hardware stores, expat groups and clubs", "Hardware and DIY stores in and around Ottobrunn, expat groups, Indian associations in Munich, sports clubs, culture and offices."),
}
PARTS = {m[1]: m[0] for m in re.finditer(r'<section class="page" id="(\w+)">.*?</section>', sections, re.S)}
assert list(PARTS) == list(META)
def path(i): return "/" if i == "home" else f"/{i}/"
OWNER = {x: pid for pid, body in PARTS.items() for x in re.findall(r'\bid="([\w-]+)"', body)}
def target(x): return path(x) if x in PARTS else f"{path(OWNER[x])}#{x}"
def links(text, pid):
    # Links are written as #id in the content. Point each one at the page that holds it.
    def fix(m):
        x = m[1]
        return m[0] if x == "main" or (x not in PARTS and OWNER[x] == pid) else f'href="{target(x)}"'
    return re.sub(r'href="#(?!i-)([\w-]+)"', fix, text)
# Addresses from when the site was a single page, such as /#doctors
MOVED = {x: target(x) for x in OWNER if OWNER[x] != "home"}
MOVED |= {"life": "/guide/", "india": target("associations")}

def shell(pid, title, desc, body, extra=""):
    text = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#8f181c">
{extra}<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('ottobrunn-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="/style.css?v={ver}">
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{sprite}</svg>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="#home" aria-label="Ottobrunn.in home"><img src="/logo.svg" alt="" width="42" height="42"><span class="wordmark"><span class="wm"><b>Ottobrunn</b><i>.in</i></span><small>Community guide · unofficial</small></span></a>
<nav class="tabs" aria-label="Main">{tabs}</nav>
<button type="button" id="theme" class="iconbtn" aria-label="Switch between light and dark">{ico("moon","moon")}{ico("sun","sun")}</button>
</div></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer><div class="wrap"><p>{DISC}</p><p>Information collected in December 2026 and may change. Please check with the organisation before relying on it.</p></div></footer>
<nav class="bottom" aria-label="Main, mobile">{bottom}</nav>
<script src="/app.js?v={ver}" defer></script>
</body>
</html>
'''
    text = text.replace(f'data-tab="{pid}"', 'aria-current="page"')
    return links(re.sub(r' data-tab="\w+"', "", text), pid)

for pid, (title, desc) in META.items():
    extra = f'<link rel="canonical" href="{SITE}{path(pid)}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Ottobrunn.in">\n<meta property="og:url" content="{SITE}{path(pid)}">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n'
    if pid == "home":
        extra += f'<script>(function(m,h){{if(m.hasOwnProperty(h))location.replace(m[h])}})({json.dumps(MOVED)},location.hash.slice(1))</script>\n'
    out = ROOT / path(pid).strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(shell(pid, title, desc, PARTS[pid], extra), encoding="utf-8")

lost = '<section class="page"><div class="wrap"><div class="page-head"><h1>Page not found</h1><p class="lead">That address doesn’t exist. Try the menu, or go back to the start.</p></div><a class="btn primary" href="#home">Go to the home page</a></div></section>'
(ROOT/"404.html").write_text(shell("404", "Page not found · Ottobrunn.in", "Page not found.", lost, '<meta name="robots" content="noindex">\n'), encoding="utf-8")
today = datetime.date.today().isoformat()
urls = "".join(f"  <url><loc>{SITE}{path(p)}</loc><lastmod>{today}</lastmod></url>\n" for p in META)
(ROOT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
print("built", len(META), "pages;", ndoc, "practices,", npharm, "pharmacies,", nstore, "stores")
