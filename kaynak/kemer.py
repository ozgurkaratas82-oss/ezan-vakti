# kemerli widget resimleri: tek{n} küçük boy, pen{takım}{sıradaki} orta boy
import re
s=open('uyg/sekil.py').read();exec(s[:s.index("with P() as p:")])
O.update({11:.355,3:.5,4:.48,5:.5,1:.385,12:.5});SET=[[11,3,4,5,1,12],[2,6,10,7,9,8]]
for n in range(1,13):IM[n]=b(f'temalar/{n}.jpg')
from PIL import Image
sil=lambda x:re.sub(r'<text.*?</text>','',x)
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':360,'height':180},device_scale_factor=3)
    def cek(ic,ad,w,h):
        g.set_content('<style>body{margin:0;background:#000}.w{display:block}</style>'+sil(ic));g.wait_for_timeout(250);g.screenshot(path='/tmp/k.png',clip={'x':0,'y':0,'width':w,'height':h});Image.open('/tmp/k.png').convert('RGB').save(f'temalar/{ad}.jpg',quality=86)
    for n in range(1,13):cek(tekkemer(n),f'tek{n}',158,158)
    for t in (0,1):
        for i in range(6):T[:]=SET[t];cek(pencere(i),f'pen{t}{i}',338,158)
