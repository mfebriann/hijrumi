"""Uji pengambil video tanpa jaringan."""
from update_videos import latest

def entry(n,link):
    return f'<entry><yt:videoId>{n}</yt:videoId><title>Judul {n}</title><link rel="alternate" href="{link}"/><published>2026-12-2{n[-1]}T00:00:00+00:00</published></entry>'
feed=('<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015">'
    +''.join(entry(f'video00000{i}',f'https://www.youtube.com/shorts/video00000{i}') for i in (2,7,1,5,3,4,6))
    +entry('bad"<id>'.replace('"','').replace('<','&lt;'),'javascript:alert(1)')+'</feed>')
found=latest(feed)
assert [v['id'] for v in found]==[f'video00000{i}' for i in (7,6,5,4,3)],found
assert found[0]==dict(id='video000007',title='Judul video000007',url='https://www.youtube.com/shorts/video000007',date='2026-12-27')
print('OK')
