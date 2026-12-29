"""Update only public video metadata. Does not download audio or video.
Run from the website folder: python3 tools/refresh-youtube.py.
Review the new JSON before publishing. A failed request leaves the old list intact.
"""
from pathlib import Path
import json, urllib.request, xml.etree.ElementTree as ET, re
CHANNEL='UCGzFF7qaW7zYIeJkqYsEcOA'
url='https://www.youtube.com/xml/feeds/videos.xml?channel_id='+CHANNEL
def parse(raw):
    ns={'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015'}
    root=ET.fromstring(raw)
    entries=[]
    for i in root.findall('a:entry',ns):
        ident=i.findtext('yt:videoId',default='',namespaces=ns)
        owner=i.findtext('yt:channelId',default='',namespaces=ns)
        title=i.findtext('a:title',default='',namespaces=ns)
        if owner!=CHANNEL or not re.fullmatch(r'[A-Za-z0-9_-]{11}',ident) or not title.strip():continue
        entries.append({'id':ident,'title':title,'label':'YouTube · Public upload','url':'https://www.youtube.com/watch?v='+ident,'image':'https://i.ytimg.com/vi/'+ident+'/hqdefault.jpg'})
    return entries
if __name__=='__main__':
    with urllib.request.urlopen(url,timeout=20) as r: rows=parse(r.read(2_000_000))
    if not rows:raise SystemExit('No matching public videos; existing catalog untouched.')
    p=Path(__file__).resolve().parents[1]/'data'/'youtube.json'
    p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Updated',len(rows),'public video metadata entries.')
