s=open('uyg/simdi.py').read();exec(s[:s.rindex("with P() as p:")])
J=lambda f:b(f'temalar/{f}.jpg')
# telefondaki çizimin aynısı: pişmiş resim + yazılar
def pen(i,t=0):
    x=''.join(f"<text x='{36+n*160.8+69}' y='376' font-size='33' font-weight='600' text-anchor='middle' fill='{SARI if n==i else '#fff'}'>{V[n]}</text><text x='{36+n*160.8+69}' y='430' font-size='45' font-weight='700' text-anchor='middle' fill='{SARI if n==i else '#fff'}'>{S[n]}</text>" for n in range(6))
    return f"<div class=q style='width:338px;height:158px'><svg width=338 height=158 viewBox='0 0 1014 474'><image href='{J(f'pen{t}{i}')}' width=1014 height=474 />{x}</svg><div style='position:absolute;left:14px;right:14px;top:9px;display:flex;justify-content:space-between;align-items:center;font:600 15px Inter'><span>Pendik</span><b style='color:{SARI};font-size:19px'>{K}</b></div></div>"
kk=f"<div class=q style='width:158px;height:158px;background:url({J('tek4')}) 0/100%'><div style='position:absolute;left:0;right:0;bottom:16px;text-align:center;font:600 12px Inter'>Öğle 13:11<div style='font:700 21px Inter;color:{SARI}'>{K}</div></div></div>"
kare=kt('k',0)
with P() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1200,'height':900},device_scale_factor=2)
    X="<style>.q{position:relative;border-radius:24px;overflow:hidden;color:#fff;background:#000}body{background:#dfe5ee}.k{display:grid;grid-template-columns:110px 158px 338px;gap:22px 28px;align-items:center;padding:30px;width:max-content}.k h2{margin:0;font-size:19px}.k h3{margin:0;font-size:19px;text-align:left}div.w{box-sizing:border-box!important}</style>"
    g.set_content(CSS+X+f"<div class=k id=k><span></span><h2>Küçük Kare</h2><h2>Düz Orta</h2><h3>Resimli</h3>{kare}{kt('o',0)}<h3>Siyah</h3>{kt('k',1)}{kt('o',1)}<h3>Kemerli</h3>{kk}{pen(2)}</div>");g.wait_for_timeout(1200);g.locator('#k').screenshot(path='Widget Secenekleri.png')
    for w,h in((390,844),(375,620)):
        c=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2);c.add_init_script("localStorage.setItem('ezan.kisi','{\"ad\":\"Özgür\",\"tam\":\"Özgür\"}');localStorage.setItem('ezan.bayan','false');localStorage.setItem('ezan.elle','true')");g=c.new_page();g.on('pageerror',lambda e:print('HATA',e));g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(500);g.click('nav [data-k=daha]');g.click('[data-s=ayar]');g.evaluate('dic.scrollTop=9999');g.wait_for_timeout(300);g.screenshot(path=f'uyg/ay{w}.png')
from PIL import Image
a=Image.open('Widget Secenekleri.png').convert('RGB');z=Image.open('uyg/ay390.png').convert('RGB');I=Image.new('RGB',(a.width+z.width+40,max(a.height,z.height)),(223,229,238));I.paste(a,(0,0));I.paste(z,(a.width+20,0));I.save('Widget Secenekleri.png')
