"""Met à jour data/videos.json depuis le flux public YouTube, puis reconstruit le site."""
import json,re,sys,urllib.request as r,xml.etree.ElementTree as E,pathlib
C='UCmwljm4AmHhMEzi4oAxhyNQ'; P=pathlib.Path(__file__).parent/'data'/'videos.json'
N={'a':'http://www.w3.org/2005/Atom','y':'http://www.youtube.com/xml/schemas/2015'}
old={v['id']:v for v in json.loads(P.read_text())} if P.exists() else {}
try:
    x=open(sys.argv[1]).read() if len(sys.argv)>1 else r.urlopen('https://www.youtube.com/feeds/videos.xml?channel_id='+C,timeout=30).read()
    new=[]
    for e in E.fromstring(x).findall('a:entry',N):
        i=e.find('y:videoId',N).text
        if re.fullmatch(r'[\w-]{11}',i): new.append({**old.get(i,{}),'id':i,'title':e.find('a:title',N).text,'date':e.find('a:published',N).text[:10]})
    if new:
        new.sort(key=lambda v:v['date'],reverse=True); P.write_text(json.dumps(new,ensure_ascii=False,indent=1)+'\n'); print(len(new),'vidéos')
except Exception as e: print('Flux indisponible, liste conservée :',e)
import build
