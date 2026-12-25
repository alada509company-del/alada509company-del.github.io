"""Met à jour data/videos.json depuis les flux publics des 14 chaînes, puis reconstruit le site."""
import json, re, urllib.request as r, xml.etree.ElementTree as E, pathlib
from concurrent.futures import ThreadPoolExecutor
D = pathlib.Path(__file__).parent; P = D/'data'/'videos.json'
CH = {c: i for i, c in re.findall(r"'(UC[\w-]{22})','(\w\w)'", (D/'build.py').read_text())}
DEBUT = '2026-12-01'  # les vidéos plus anciennes des chaînes traduites n'ont pas le format Curious Wolf
N = {'a': 'http://www.w3.org/2005/Atom', 'y': 'http://www.youtube.com/xml/schemas/2015'}
V = json.loads(P.read_text())
if isinstance(V, list): V = {'en': V}
def flux(c):
    try: return c, r.urlopen('https://www.youtube.com/feeds/videos.xml?channel_id='+CH[c], timeout=30).read()
    except Exception as e: print(c, 'flux indisponible, liste conservée :', e); return c, None
for c, x in ThreadPoolExecutor(5).map(flux, CH):
    if not x: V.setdefault(c, []); continue
    old = {v['id']: v for v in V.get(c, [])}; new = []
    for e in E.fromstring(x).findall('a:entry', N):
        i = e.find('y:videoId', N).text; d = e.find('a:published', N).text[:10]
        if re.fullmatch(r'[\w-]{11}', i) and (c == 'en' or d >= DEBUT): new.append({**old.get(i, {}), 'id': i, 'title': e.find('a:title', N).text, 'date': d})
    new.sort(key=lambda v: v['date'], reverse=True); V[c] = new or V.get(c, [])
    print(c, len(V[c]))
P.write_text(json.dumps(V, ensure_ascii=False, indent=1)+'\n')
import build
