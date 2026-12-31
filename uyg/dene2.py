from playwright.sync_api import sync_playwright
from PIL import Image
import sys
S=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in [(390,844),(375,620),(844,390)]:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<h else 1.5,geolocation={'latitude':40.91,'longitude':29.30},permissions=['geolocation'],timezone_id='Europe/Istanbul',locale='tr-TR',has_touch=True)
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
        g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(900)
        R=[]
        def cek(n):
            f=f'/tmp/e_{w}_{n}.png';g.screenshot(path=f,timeout=60000);R.append(Image.open(f))
            o=g.evaluate("(()=>{const s=document.querySelector('section.on');return [s.scrollHeight-s.clientHeight,document.documentElement.scrollWidth-innerWidth]})()")
            if max(o)>0:print('TASMA',w,n,o)
        cek('vakit');print(w,g.inner_text('#yer'),'|',g.inner_text('#sad'),g.inner_text('#kalan'),'|',g.inner_text('#gunc'))
        g.click('nav [data-k=kible]');g.wait_for_timeout(700)
        if w==390:g.evaluate("(()=>{const e=new Event('deviceorientationabsolute');e.absolute=true;e.alpha=360-139;dispatchEvent(e)})()");g.wait_for_timeout(1500)
        cek('kible');print('kıble',g.inner_text('#kderece'),g.inner_text('#kdurum'))
        g.click('nav [data-k=tesbih]')
        for _ in range(9):g.locator('#tsahne').dispatch_event('click');g.wait_for_timeout(60)
        g.wait_for_timeout(700);cek('tesbih');print(g.inner_text('#tsay'))
        g.click('nav [data-k=sure]');cek('sure');g.click('#sliste [data-i="12"]');g.wait_for_timeout(200);cek('oku');g.click('#okapat')
        g.click('nav [data-k=daha]');cek('daha')
        for k in ['hadis','tecvit','dini','hafta']:g.click(f'#dic [data-s={k}]');cek(k);g.click('#daha header [data-s=""]')
        if er:print('HATA',er[:4])
        n=5 if w<h else 3
        W=(R[0].width+20)*n;import math
        I=Image.new('RGB',(W,(R[0].height+20)*math.ceil(len(R)/n)),'white')
        for i,m in enumerate(R):I.paste(m,((i%n)*(m.width+20),(i//n)*(m.height+20)))
        I.save(f'uyg/s_{w}.png')
    b.close()
