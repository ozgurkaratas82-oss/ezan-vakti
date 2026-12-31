from playwright.sync_api import sync_playwright
from PIL import Image
S=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,hh in [(390,844),(375,600)]:
        c=b.new_context(viewport={'width':w,'height':hh},device_scale_factor=2,geolocation={'latitude':40.91,'longitude':29.30},permissions=['geolocation'],timezone_id='Europe/Istanbul');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.click('#bul');g.wait_for_timeout(400);print(w,g.inner_text('#msg'),er)
        tas=lambda n:print(w,hh,n,'tasma',g.evaluate("(()=>{const m=document.querySelector('main');return [m.scrollHeight-m.clientHeight,m.scrollWidth-m.clientWidth]})()"))
        def cek(n):
            tas(n)
            f=f'/tmp/{w}{n}.png';g.screenshot(path=f);S.append(f)
        cek('vakit');g.click('nav [data-s=hadis]');cek('hadis')
        for i in range(18):
            g.click('#hi');o=g.evaluate("(()=>{const m=document.querySelector('main');return m.scrollHeight-m.clientHeight})()")
            if o>0:print('hadis tasma',i,o)
        g.click('nav [data-s=tecvit]')
        for k in range(4):
            g.locator('#grup button').nth(k).click()
            for d in range(g.locator('#dersler button').count()):
                g.locator('#dersler button').nth(d).click();o=g.evaluate("(()=>{const m=document.querySelector('main');return m.scrollHeight-m.clientHeight})()")
                if o>0:print('tecvit tasma',k,d,o)
        g.locator('#grup button').nth(1).click();g.locator('#dersler button').nth(1).click();cek('tecvit')
        g.click('nav [data-s=vakit]');g.click('#zil');cek('zil')
    b.close()
for r,o in ((S[:4],'onizleme'),(S[4:],'kucuk')):
    I=[Image.open(x) for x in r];W=sum(i.width for i in I)+30*(len(I)-1);a=Image.new('RGB',(W,I[0].height),'white');x=0
    for i in I:a.paste(i,(x,0));x+=i.width+30
    a.save(f'/home/claude/namaz/uyg/{o}.png')
