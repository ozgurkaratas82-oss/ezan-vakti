import base64
from playwright.sync_api import sync_playwright as P
from PIL import Image
V=['İmsak','Güneş','Öğle','İkindi','Akşam','Yatsı'];S=['06:49','08:20','13:11','15:31','17:51','19:18']
b64=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def w(boy,sy,i=2,tema=4,kal='1:42:18'):
    W,H={'k':(158,158),'o':(338,158),'b':(338,354)}[boy];bu=boy=='b';k=boy=='k';B=lambda a,c:c if sy else a;sari='#ffd27a'
    st=f"width:{W}px;height:{H}px;"+("background:#000;box-shadow:0 0 0 1px #ffffff30" if sy else f"background:url({b64(f'temalar/w{tema}.jpg')}) 50%/cover")
    sol=f"<div><div style='font:600 {B(18,24) if bu else B(13,18)}px Inter'>Pendik</div><div style='font:400 {B(15,16) if bu else B(11,14)}px Inter;color:{B('#dfe4f0','#fff')}'>{V[i]}{' '+S[i] if k else ' Vaktine Kalan'}</div></div>"
    say=f"<div style='font:700 {B(34,40) if bu else (B(24,31) if k else B(26,36))}px Inter;font-variant-numeric:tabular-nums;color:{sari};line-height:1.1'>{kal}</div>"
    if k:ic=("" if sy else "<s></s>")+sol+("<s></s>" if sy else "")+say
    else:
        r=''.join(f"<div style='text-align:center;color:{sari if n==i else '#fff'}'><div style='font:500 {B(13,15) if bu else B(11,13)}px Inter'>{V[n]}</div><div style='font:700 {B(17,19) if bu else B(14,17)}px Inter'>{S[n]}</div></div>" for n in range(6))
        ic=("" if sy else "<s></s>")+f"<div style='display:flex;justify-content:space-between;align-items:flex-end'>{sol}{say}</div>"+("<s></s>" if sy else f"<div style='height:{14 if bu else 7}px'></div>")+f"<div style='display:flex;justify-content:space-between'>{r}</div>"
    if sy and bu:ic=f"<div style='display:flex;justify-content:space-between;align-items:flex-end'>{sol}{say}</div>"+''.join(f"<s></s><div style='display:flex;justify-content:space-between;align-items:center;line-height:1.15;color:{sari if n==i else '#fff'}'><b style='font:600 23px Inter'>{V[n]}</b><b style='font:700 27px Inter'>{S[n]}</b></div>" for n in range(6))
    return f"<div class=w style='{st}'>{ic}</div>"
def tel(ad,sy):
    tm=dict(i=4,tema=1,kal='1:15:40')
    return f"<section><h2>{ad}</h2><div class=t><div class=u>16:35</div>{w('o',sy,**tm)}<div class=r>{w('k',sy,**tm)}<div class=g>{'<i></i>'*4}</div></div><div class=g style='grid-template-columns:repeat(4,1fr);width:338px;margin-top:6px'>{'<i></i>'*8}</div></div></section>"
C="<meta charset=utf8><style>body{margin:0;background:#fff;font-family:Inter;color:#111}main{display:flex;gap:34px;padding:30px;width:max-content}h2{font-size:22px;text-align:center;margin:0 0 14px}.w{box-sizing:border-box;border-radius:24px;padding:12px;display:flex;flex-direction:column;color:#fff;overflow:hidden}.w s{flex:1}.t{width:390px;height:760px;border-radius:46px;background:linear-gradient(160deg,#5b7f9c,#2a4560 55%,#1b2c42);box-sizing:border-box;padding:22px 26px;display:flex;flex-direction:column;gap:20px}.u{color:#fff;font:600 17px Inter}.r{display:flex;gap:22px}.g{display:grid;grid-template-columns:1fr 1fr;gap:20px 26px;width:158px;justify-items:center}.g i{width:60px;height:60px;border-radius:15px;background:#ffffff26}.kol{display:flex;flex-direction:column;gap:16px}</style>"
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1300,'height':860},device_scale_factor=2)
    g.set_content(C+f"<main>{tel('Resimli Widget',0)}{tel('Siyah Widget',1)}<section><h2>Büyük Boy</h2><div class=kol>{w('b',0,2,10)}{w('b',1)}</div></section></main>");g.wait_for_timeout(600);g.screenshot(path='Widget Gorunumleri.png',full_page=True)
    T=[(0,2,'1:19:05'),(1,6,'0:48:12'),(2,10,'1:42:18'),(3,7,'1:04:50'),(4,9,'1:15:40'),(5,8,'0:41:22')]
    g=b.new_page(viewport={'width':1130,'height':440},device_scale_factor=2);g.set_content(C+"<main style='display:grid;grid-template-columns:repeat(3,338px);gap:26px'>"+''.join(f"<section><h2 style='font-size:17px;margin-bottom:9px'>{V[i]}</h2>{w('o',0,i,t,k)}</section>" for i,t,k in T)+"</main>");g.wait_for_timeout(600);g.screenshot(path='Widget Vakitlere Gore.png',full_page=True)
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);c.add_init_script("localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.setItem('ezan.bayan','false');localStorage.setItem('ezan.elle','true')");g=c.new_page();g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(500);g.click('nav [data-k=daha]');g.click('[data-s=ayar]');g.wait_for_timeout(300);print('ayar taşma',g.evaluate('dic.scrollHeight-dic.clientHeight'));g.screenshot(path='uyg/ay.png')
