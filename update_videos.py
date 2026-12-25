"""Ambil 5 video publik terbaru dari RSS channel Hijrumi, tulis ke videos.js. Tanpa kunci API."""
import json,re,urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL='UCO-dcYNQgtnYDgcRjX9W4OQ'
FEED='https://www.youtube.com/feeds/videos.xml?channel_id='+CHANNEL
NS={'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015'}

def latest(xml,count=5):
    found=[]
    for e in ET.fromstring(xml).findall('a:entry',NS):
        ident=e.findtext('yt:videoId','',NS)
        link=e.find("a:link[@rel='alternate']",NS)
        url=link.get('href','') if link is not None else ''
        if re.fullmatch(r'[\w-]{11}',ident) and url.startswith('https://www.youtube.com/'):
            found.append(dict(id=ident,title=e.findtext('a:title','',NS),url=url,date=e.findtext('a:published','',NS)[:10]))
    return sorted(found,key=lambda v:v['date'],reverse=True)[:count]

if __name__=='__main__':
    with urllib.request.urlopen(FEED,timeout=30) as res:
        videos=latest(res.read())
    if not videos:raise SystemExit('Feed kosong; videos.js lama dipertahankan.')
    Path(__file__).with_name('videos.js').write_text('window.VIDEOS='+json.dumps(videos,ensure_ascii=False,indent=1)+';\n','utf8')
    print(len(videos),'video ditulis')
