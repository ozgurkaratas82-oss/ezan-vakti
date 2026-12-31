from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in [(390,844),(375,620)]:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,geolocation={'latitude':40.91,'longitude':29.30},permissions=['geolocation'],timezone_id='Europe/Istanbul',locale='tr-TR')
        c.add_init_script("window.DeviceOrientationEvent&&(DeviceOrientationEvent.requestPermission=async()=>'granted')")
        c.add_init_script("localStorage.getItem('ezan.kisi')||localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.getItem('ezan.bayan')||localStorage.setItem('ezan.bayan','false')");g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None)
        g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(700);S=[]
        def cek():g.screenshot(path='/tmp/z.png',timeout=60000);S.append(Image.open('/tmp/z.png').copy())
        g.click('nav [data-k=tesbih]')
        for _ in range(9):g.locator('#tsahne').dispatch_event('click');g.wait_for_timeout(40)
        g.wait_for_timeout(900);cek()
        g.click('nav [data-k=sure]');bo=[]
        for i in range(26):
            g.locator(f'#sliste [data-i="{i}"]').click();g.wait_for_timeout(60)
            r=g.evaluate("(()=>{const o=oic,e=o.getBoundingClientRect(),c=[...o.children].map(x=>x.getBoundingClientRect());return [parseFloat(o.style.getPropertyValue('--b')),Math.min(...c.map(x=>x.top))>=e.top-1&&Math.max(...c.map(x=>x.bottom))<=e.bottom+1,oad.textContent]})()");bo.append(r)
            if i in(1,11,13,17,25):cek()
            g.click('#okapat')
        print(w,h,'sığmayan:',[x[2] for x in bo if not x[1]],'| en küçük yazı:',sorted([(round(x[0]),x[2]) for x in bo])[:6])
        g.click('nav [data-k=kible]');g.wait_for_timeout(300);g.evaluate("(()=>{const e=new Event('deviceorientationabsolute');Object.defineProperty(e,'absolute',{value:true});Object.defineProperty(e,'alpha',{value:200});dispatchEvent(e)})()");g.wait_for_timeout(400);g.click('#kayarac');cek()
        if w==390:
            print(g.evaluate("""(()=>{const T=EZAN_TEST,f=(d,la,lo)=>T.gunes(Date.parse(d),{la,lo});return ['Ardahan açı '+T.kibleAci({la:41.1105,lo:42.7022}).toFixed(1)+' (Diyanet 188)','25 Aralık 12:40 güneş '+f('2026-12-25T12:40+03:00',41.1105,42.7022).az.toFixed(2),'10 Mayıs 12:19 güneş '+f('2026-05-10T12:19+03:00',41.1105,42.7022).az.toFixed(2)]})()"""))
            g.click('#kgunes');print(g.inner_text('#kaic [role=status]'));g.fill('#kla','41,1105');g.click('#kkaydet');print(g.inner_text('#kaic [role=status]'));g.fill('#klo','42.7022');g.click('#kkaydet');g.click('#kkapat');print(g.inner_text('#kderece'),g.inner_text('#kyer'))
        print('HATA',er[:3])
        I=Image.new('RGB',((w*2+16)*len(S),h*2),'white')
        for i,m in enumerate(S):I.paste(m,(i*(w*2+16),0))
        I.save(f'uyg/y_{w}.png')
    b.close()
