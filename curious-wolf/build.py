"""Construit le site en 14 langues : anglais à la racine, les autres dans <langue>/.
Les textes sont dans i18n/<langue>.txt. Lancer : python3 build.py"""
import json, html, pathlib, re
R = pathlib.Path(__file__).parent
VID = json.loads((R/'data/videos.json').read_text())
DATES = json.loads((R/'i18n/dates.json').read_text())
E = html.escape
BASE = 'https://curiouswolf.alada509company.workers.dev/'
yt = lambda i, t=0: f'https://www.youtube.com/watch?v={i}' + (f'&t={t}s' if t else '')

LANGS = [('Curious Wolf','English','UCmwljm4AmHhMEzi4oAxhyNQ','en'),('Loup Curieux','Français','UCi7HEnN-fhc_IqbNIKCbYJQ','fr'),
 ('Lobo Curioso','Español','UCg_W9X5YBpNRmt35kIXb__A','es'),('Lobo Curioso','Português','UCZZ6wF3c-OblIG6k8B8a2vQ','pt'),
 ('Lupo Curioso','Italiano','UCYBqBBgIAVIuKzGvjxnwS8A','it'),('Neugieriger Wolf','Deutsch','UCej6G0V_PyxYcFM20-4no4Q','de'),
 ('Nieuwsgierige Wolf','Nederlands','UCmh2wy3OswN3e7u0TgHL9sA','nl'),('Ciekawy Wilk','Polski','UC68w-KKP_pXjPu031tApKTw','pl'),
 ('Meraklı Kurt','Türkçe','UCxbtSUjP9SQAxxwUfIGMF1Q','tr'),('Любопытный волк','Русский','UCNQ97aixRKQUsH57cbm285w','ru'),
 ('الذئب الفضولي','العربية','UCMztM6NRWEmQ4mWuHus8XVQ','ar'),('好奇心旺盛なオオカミ','日本語','UCpKZggTf7BnLTbVifQ1kDxQ','ja'),
 ('호기심 많은 늑대','한국어','UC5OSvFEskFcflJew0uRVmKA','ko'),('Sói Tò Mò','Tiếng Việt','UCl4e7235rF26ktO7bDFJo9w','vi')]

CC = 'https://creativecommons.org/licenses/'; W = 'https://commons.wikimedia.org/wiki/File:'
PH = [('Llullaillaco','Dick Culbert','CC BY 2.0',CC+'by/2.0','Llullaillaco_del_este_(26535509125).jpg'),
 ('Ötzi axe replica','Bullenwächter','CC BY 3.0',CC+'by/3.0','ReconstructedOetziAxe.jpg'),
 ('Richat','Clemens Schmillen','CC BY-SA 4.0',CC+'by-sa/4.0','RichatStructure.jpg'),
 ('Pectinatella magnifica','Jomegat','CC BY-SA 3.0',CC+'by-sa/3.0','Pectinatella_magnifica_8568.jpg'),
 ('Pompeii','Gary Todd','Public domain','','Pompeii_Ruins_&_Mt._Vesuvius_(48442337717).jpg'),
 ('Saqqara','Charles J. Sharp','CC BY-SA 3.0',CC+'by-sa/3.0','Saqqara_pyramid_ver_2.jpg'),
 ('Naica','Alexander Van Driessche','CC BY 3.0',CC+'by/3.0','Cristales_cueva_de_Naica.JPG'),
 ('Veryovkina','Petr Lyubimov','CC BY-SA 4.0',CC+'by-sa/4.0','Veryovkina_cave._Babatunda_pit.jpg'),
 ('Lake Vostok','NASA Goddard Space Flight Center','Public domain','','Lake_Vostok_Sat_Photo_color.jpg')]

# séparateur des milliers, unité
NUM = dict(en=',', fr='\u202f', es='', pt='.', it='', de='.', nl='.', pl='', tr='.', ru='\u202f', ar=',', ja=',', ko=',', vi='.')
UNIT = dict(ru='м', ar='م')
F = {'': 'Anton&family=Hanken+Grotesk:wght@400;500;600;700', 'ru': 'Oswald:wght@700&family=Hanken+Grotesk:wght@400;500;600;700&family=Anton', 'ar': 'Lalezar&family=Cairo:wght@400;600;700&family=Anton',
     'ja': 'Dela+Gothic+One&family=Noto+Sans+JP:wght@400;500;700&family=Anton', 'ko': 'Black+Han+Sans&family=Noto+Sans+KR:wght@400;500;700&family=Anton'}

# étapes : id, image, classe, altitude en mètres, vidéo, seconde
ST = [('summit','','first',6723,'448ehU4YamE',0),('otzi','axe','otzi',3210,'mexy21AJCuo',0),('sahara','richat','richat fill',400,'OJKKEqnegSA',770),
 ('river','blob','blob',0,'f3Yx1VNbktQ',645),('pompeii','pompeii','pomp',-6,'oz6UeSkdEPU',0),('saqqara','saqqara','saq',-11,'pe-2SqsVTuc',0),
 ('naica','naica','naica fill',-300,'DHvMsG4Gcu8',188),('veryovkina','veryovkina','very fill',-2209,'DHvMsG4Gcu8',314),('vostok','vostok','vostok',-3769,'NdaMZjWmaTE',970)]

ARTS = [
 dict(slug='river-blob', img='blob', cls='riv', v='f3Yx1VNbktQ', t=645, src=[('USGS Nonindigenous Aquatic Species: Pectinatella magnifica','https://nas.er.usgs.gov/queries/FactSheet.aspx?SpeciesID=277'),('Missouri Department of Conservation: Bryozoans','https://mdc.mo.gov/discover-nature/field-guide/bryozoans-moss-animals')]),
 dict(slug='otzi-new-face', img='axe', cls='axe', v='mexy21AJCuo', t=0, src=[('Wang et al., Cell Genomics (2023), genome','https://doi.org/10.1016/j.xgen.2023.100377'),('Maixner et al., Current Biology (2018), last meal','https://doi.org/10.1016/j.cub.2018.05.067'),('Artioli et al., PLOS ONE (2017), copper','https://doi.org/10.1371/journal.pone.0179263')]),
 dict(slug='pompeii-dna', img='pompeii', cls='ash', v='oz6UeSkdEPU', t=507, src=[('Pellecchia et al., Current Biology (2024)','https://doi.org/10.1016/j.cub.2024.10.007')]),
]

# versions traduites déjà en ligne, à préférer à l'originale anglaise
OWN = dict(ja={'OJKKEqnegSA': 'gEQkYUAOrJM', 'f3Yx1VNbktQ': 'Rm16SLBkO_Q', 'NdaMZjWmaTE': 'lV7tMaSMlLk'})

def load(l):
    ui, sec, cur = {}, {}, None
    for x in (R/f'i18n/{l}.txt').read_text().splitlines():
        if x.startswith('== '): cur = sec.setdefault(x[3:], [])
        elif cur is None: k, v = x.split('=', 1); ui[k] = v
        else: cur.append(x)
    ui['S'] = [ui[f's{i}'].split('|') for i in range(1, 10)]
    assert all(len(x) == 4 for x in ui['S']), l
    em = lambda x: re.sub(r'\*(.+?)\*', r'<em>\1</em>', E(x, quote=False))
    return ui, {k: (*v[0].split('|'), ''.join(f'<h2>{em(x[2:])}</h2>' if x.startswith('# ') else f'<p>{em(x)}</p>' for x in v[1:])) for k, v in sec.items()}
I = {c: load(c) for *_, c in LANGS}

def alt(m, l):
    n = f'{abs(m):,}'.replace(',', NUM[l]); u = UNIT.get(l, 'm')
    return '\u2066' + ('−' if m < 0 else '') + n + '\u2069\u00a0' + u
def date(d, l):
    y, m, j = d.split('-'); return DATES[l][int(m)-1].replace('{d}', str(int(j))).replace('{y}', y)
def link(v, sec, l):
    own = OWN.get(l, {}).get(v)
    if own: return f'href="{yt(own)}"', ''
    return f'href="{E(yt(v, sec))}"', '' if l == 'en' else f' <small>({I[l][0]["eng"]})</small>'

DETECT = """<script>try{const L=%s,s=localStorage.getItem('cw-lang'),l=s||(navigator.languages||[navigator.language]).map(x=>x.slice(0,2).toLowerCase()).find(x=>L.includes(x));if(l&&l!='en'&&L.includes(l))location.replace(l+'/'+location.hash)}catch(e){}</script>""" % json.dumps([c for *_, c in LANGS])

def page(l, name, title, desc, body, cls='', js=''):
    t = I[l][0]; up = '' if l == 'en' else '../'; fn = '' if name == 'index.html' else name
    path = lambda c: up + ('' if c == 'en' else c+'/') + name
    yturl = next(f'https://www.youtube.com/channel/{i}' for _,_,i,c in LANGS if c == l)
    ph = ''.join(f'<p dir="ltr">{E(a)}: <a href="{E(W+f)}">{E(b)}</a>, ' + (f'<a href="{u}">{c}</a>' if u else t['pd']) + '</p>' for a,b,c,u,f in PH)
    menu = ''.join(f'<a href="{path(c)}" lang="{c}" hreflang="{c}" data-l="{c}"{" aria-current=page" if c == l else ""}>{g}</a>' for _,g,_,c in LANGS)
    now = next(g for _,g,_,c in LANGS if c == l)
    hl = ''.join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{"" if c=="en" else c+"/"}{fn}">' for *_, c in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{fn}">'
    out = f'''<!DOCTYPE html>
<html lang="{l}"{" dir=rtl" if l == "ar" else ""}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{DETECT if l == "en" and name == "index.html" else ""}
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}img/share.jpg"><meta name="twitter:card" content="summary_large_image">
{hl}
<link rel="icon" href="{up}img/icon.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={F.get(l, F[""])}&display=swap"><link rel="stylesheet" href="{up}style.css"></head>
<body class="{cls}"><a class="skip" href="#main">{t["skip"]}</a>
<header><a href="{up if l == "en" else ""}index.html" aria-label="Curious Wolf"><img src="{up}img/wolf.webp" alt="" width="46" height="46">{"Curious Wolf" if cls else ""}</a><a href="index.html#videos">{t["vid"]}</a><a href="index.html#journal">{t["jour"]}</a><a class="h" href="about.html">{t["how"]}</a><details class="lm"><summary aria-label="{t["langs"]}: {now}">{now}</summary><nav aria-label="{t["langs"]}">{menu}</nav></details></header>
<main id="main">{body}</main>
<footer><div class="in"><p>{t["foot"]}</p><nav><a href="{yturl}">YouTube</a><a href="about.html">{t["how"]}</a></nav>
<details><summary>{t["cred"]}</summary>{ph}<p>{t["cl"]}</p></details></div></footer><script src="{up}lang.js"></script>{js}</body></html>'''
    p = R/('.' if l == 'en' else l)/name; p.parent.mkdir(exist_ok=True); p.write_text(out)

for l, (t, sec) in I.items():
    up = '' if l == 'en' else '../'
    yturl = next(f'https://www.youtube.com/channel/{i}' for _,_,i,c in LANGS if c == l)
    s = ''
    for (i, im, c, m, v, tc), (h, p, w, al) in zip(ST, t['S']):
        pic = f'<img src="{up}img/{im}.webp" alt="{E(al)}" loading="lazy">' if im else ''
        a = t['surface'] if m == 0 else f'<bdi dir="{"rtl" if l == "ar" else "ltr"}">{alt(m, l)}</bdi>'
        href, note = link(v, tc, l)
        go = f'<div class="go"><a {href}>{w}</a>{note}</div>'
        inner = f'<span class="alt">{a}</span><h2>{h}</h2><p>{p}</p>{go}'
        if i == 'summit': inner = f'<div><span class="alt">{a}</span><h2>{h}</h2></div><div><p>{p}</p>{go}</div>'
        block = f'<div class="t">{inner}</div>'
        s += f'<section class="stop {c}" id="{i}" data-m="{m}">' + (block+pic if i == 'vostok' else pic+block) + '</section>'
    # d'abord les vidéos de la chaîne du visiteur, puis les originales anglaises
    rows = [(v, l) for v in (VID.get(l) or [])[:10]]
    if l != 'en': rows += [(v, 'en') for v in VID['en'][:max(4, 9-len(rows))]]
    vids = ''.join(f'<li><a href="{yt(v["id"])}"><span>{date(v["date"], l)}</span><b lang="{k}" dir="auto">{E(v["title"])}</b><span>{v.get("len","") if k == l else t["eng"]}</span></a></li>' for v, k in rows)
    card = lambda a: f'<a href="{a["slug"]}.html"><i><img class="{"ax" if a["img"]=="axe" else ""}" src="{up}img/{a["img"]}.webp" alt="" loading="lazy"></i><h3>{sec[a["slug"]][0]}</h3><p>{sec[a["slug"]][1]}</p></a>'
    chan = ''.join(f'<li><a href="https://www.youtube.com/channel/{i}"><bdi lang="{c}">{n}</bdi><small lang="{c}">{g}</small></a></li>' for n,g,i,c in LANGS)
    dots = ''.join(f'<a href="#{x[0]}" aria-label="{y[0]}"></a>' for x, y in zip(ST, t['S']))
    body = f'''<div class="top" data-m="6723"><h1 dir="ltr" lang="en">Curious Wolf</h1><img src="{up}img/summit.webp" alt="{t["S"][0][3]}"><div class="intro"><p>{t["intro"]}</p><a class="btn" href="{yturl}">{t["sub"]}</a></div></div>{s}
<section class="band vids" id="videos"><div class="in"><div class="head"><h2>{t["latest"]}</h2><a href="{yturl}/videos">{t["all"]}</a></div><ol>{vids}</ol></div></section>
<section class="band jour" id="journal"><div class="in"><div class="head"><h2>{t["jh"]}</h2></div><div class="arts">{"".join(map(card, ARTS))}</div></div></section>
<section class="band lang" id="languages"><div class="in"><div class="head"><h2>{t["lh"]}</h2></div><ul dir="ltr">{chan}</ul><p>{t["lp"]}</p></div></section>
<section class="band wolf"><img src="{up}img/wolf.webp" alt="" loading="lazy"><div><h2>{t["wh"]}</h2><p>{t["wp1"]}</p><p>{t["wp2"]}</p><a class="btn" href="about.html">{t["wl"]}</a></div></section>
<div class="gauge" id="gauge" data-sep="{NUM[l]}" data-u="{UNIT.get(l, "m")}"><output dir="{"rtl" if l == "ar" else "ltr"}" aria-hidden="true">{alt(6723, l)}</output><nav aria-label="{t["stops"]}">{dots}</nav></div>'''
    page(l, 'index.html', t['home'], t['desc'], body, js=f'<script src="{up}gauge.js"></script>')
    for a in ARTS:
        h, d, tx = sec[a['slug']]; href, note = link(a['v'], a['t'], l)
        rest = ''.join(f'<li><a href="{b["slug"]}.html">{sec[b["slug"]][0]}</a></li>' for b in ARTS if b is not a)
        src = ''.join(f'<li><a href="{E(u)}"><bdi>{E(n)}</bdi></a></li>' for n, u in a['src'])
        page(l, a['slug']+'.html', h, d, f'<article><div class="lead {a["cls"]}"><div><h1>{h}</h1><p>{d}</p></div><img src="{up}img/{a["img"]}.webp" alt=""></div><div class="txt">{tx}<a class="btn" {href}>{t["watch"]}{note.replace("<small>","").replace("</small>","").replace(" (", "&nbsp;(")}</a><h2>{t["src"]}</h2><ul>{src}</ul><h2>{t["more"]}</h2><ul>{rest}</ul></div></article>', 'page')
    h, d, tx = sec['about']
    page(l, 'about.html', h, d, f'<article><div class="lead blk"><div><h1>{h}</h1><p>{d}</p></div><img src="{up}img/wolf.webp" alt=""></div><div class="txt">{tx}<a class="btn" href="{yturl}">{t["sub"]}</a></div></article>', 'page')
print('Site construit :', len(I), 'langues')
