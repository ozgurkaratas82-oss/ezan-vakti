from playwright.sync_api import sync_playwright as P
from PIL import Image
from datetime import datetime
import io
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,timezone_id='Europe/Istanbul');c.add_init_script("localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.setItem('ezan.bayan','false');localStorage.setItem('ezan.elle','true');localStorage.setItem('ezan.konum','{\"la\":40.9,\"lo\":29.3,\"key\":\"9541\",\"var\":1}')")
    L=[]
    for g_ in ('2027-01-05','2027-01-06'):
        for s in ('05:30','07:30','10:30','14:30','16:40','18:40'):
            g=c.new_page();g.on('pageerror',lambda e:print('HATA',e));g.clock.install(time=datetime.fromisoformat(f'{g_}T{s}:00+03:00'));g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.clock.run_for(300);g.wait_for_timeout(500)
            L.append(Image.open(io.BytesIO(g.screenshot())));g.close()
    w,h=L[0].size;I=Image.new('RGB',(6*(w+16),2*(h+16)),'white')
    for i,m in enumerate(L):I.paste(m,((i%6)*(w+16),(i//6)*(h+16)))
    I.save('Vakit Temalari.png')
    g=c.new_page();g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(400);g.click('nav [data-k=sure]');M=[]
    for ad in ('Fâtiha Suresi','Kureyş Suresi','Mâûn Suresi','Âyetü’l-Kürsî'):
        g.click(f'#sliste [data-i]:has-text("{ad}")');g.wait_for_timeout(500);M.append(Image.open(io.BytesIO(g.screenshot())));g.click('#okapat')
    I=Image.new('RGB',(4*(w+16),h),'white')
    for i,m in enumerate(M):I.paste(m,(i*(w+16),0))
    I.save('Sureler.png')
