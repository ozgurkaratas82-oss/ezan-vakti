import base64,math
from playwright.sync_api import sync_playwright as P
V=['İmsak','Güneş','Öğle','İkindi','Akşam','Yatsı'];S=['06:49','08:20','13:11','15:31','17:51','19:18'];T=[2,6,10,7,9,8];O={2:.38,6:.40,10:.5,7:.355,9:.385,8:.5}
b=lambda f,m='jpeg':f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
IM={n:b(f'temalar/{n}.jpg') for n in T};HI=b('/mnt/user-data/uploads/adfc94a1-image.png','png')
DEF='<defs><linearGradient id="al" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0bd"/><stop offset=".35" stop-color="#dba545"/><stop offset=".6" stop-color="#8f5a17"/><stop offset="1" stop-color="#ffe09a"/></linearGradient><linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></linearGradient><filter id="par" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="4"/></filter></defs>'
u=[0]
def kemer(x,y,w,h):# Osmanlı sivri kemeri
    k=w*.62;return f'M{x} {y+h}V{y+k}C{x} {y+k*.42} {x+w*.28} {y+k*.28} {x+w/2} {y}C{x+w*.72} {y+k*.28} {x+w} {y+k*.42} {x+w} {y+k}V{y+h}Z'
def foto(d,n,x,y,w,h,z=1.0,ky=0):
    u[0]+=1;i=u[0];H=h*z;W=H*1493/640;cx=O[n]*W;return f'<clipPath id="c{i}"><path d="{d}"/></clipPath><g clip-path="url(#c{i})"><image href="{IM[n]}" x="{x+w/2-cx}" y="{y-ky}" width="{W}" height="{H}"/><path d="{d}" fill="url(#alt)"/></g>'
tx=lambda x,y,s,f,c='#fff',a='middle',w=700:f'<text x="{x}" y="{y}" font-size="{f}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
SARI='#ffd27a'
def svg(W,H,ic,bg='#000'):return f'<svg class=w width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="background:{bg}">{DEF if u[0]<999 else ""}{ic}</svg>'
def pencere(i=4):
    s=tx(14,24,'Pendik',15,a='start')+tx(324,25,'1:15:40',20,SARI,'end')
    for n in range(6):
        w=46;x=12+n*53.6;y=36;h=76;d=kemer(x,y,w,h);on=n==i
        if on:s+=f'<path d="{d}" fill="none" stroke="#ffc24a" stroke-width="9" filter="url(#par)"/>'
        s+=foto(d,T[n],x,y,w,h,1.22)+f'<path d="{d}" fill="none" stroke="url(#al)" stroke-width="{3.2 if on else 1.6}"/>'
        s+=tx(x+w/2,127,V[n],11.5,SARI if on else '#fff',w=600)+tx(x+w/2,145,S[n],15.5,SARI if on else '#fff')
    return svg(338,158,s)
def tekkemer(n=9,ad='Akşam',st='17:51',k='1:15:40'):
    d=kemer(19,5,120,148);return svg(158,158,foto(d,n,19,5,120,148,1.05)+f'<path d="{d}" fill="none" stroke="url(#al)" stroke-width="4"/><path d="{kemer(26,14,106,133)}" fill="none" stroke="#ffe7ad" stroke-opacity=".5" stroke-width="1"/>'+tx(79,106,f'{ad} {st}',13,w=600)+tx(79,133,k,24,SARI))
def hilal():
    s=f'<image href="{HI}" x="-22" y="-18" width="196" height="196"/>'+tx(176,31,'Pendik',15,a='start')+tx(176,48,'Akşama Kalan',12,a='start',w=500)+tx(176,80,'1:15:40',31,SARI,'start')
    for n in range(6):
        x=196+(n%3)*52;y=101+(n//3)*30;on=n==4;s+=tx(x,y,V[n],10.5,SARI if on else '#dfe4f0',w=600)+tx(x,y+15,S[n],14.5,SARI if on else '#fff')
    return svg(338,158,s,'#04142b')
def hilalk():return svg(158,158,f'<image href="{HI}" x="-20" y="-38" width="198" height="198"/><rect y="100" width="158" height="58" fill="#04142b" opacity=".72"/>'+tx(79,121,'Akşam 17:51',13,w=600)+tx(79,146,'1:15:40',23,SARI),'#04142b')
def madalyon():
    cx=cy=79;s='<g>'
    d=f'M{cx-60} {cy}a60 60 0 1 0 120 0a60 60 0 1 0 -120 0Z';s+=foto(d,9,19,19,120,120,1.05)+f'<circle cx="{cx}" cy="{cy}" r="68" fill="none" stroke="#2a2f3f" stroke-width="9"/>'
    a=.47*2*math.pi;s+=f'<path d="M{cx} {cy-68}A68 68 0 0 1 {cx+68*math.sin(a):.1f} {cy-68*math.cos(a):.1f}" fill="none" stroke="url(#al)" stroke-width="9" stroke-linecap="round"/>'
    return svg(158,158,s+'</g><circle cx="79" cy="79" r="61" fill="#000" opacity=".28"/>'+tx(79,74,'Akşam 17:51',13,w=600)+tx(79,101,'1:15:40',24,SARI))
def tel(ad,bg,ust,al,ik):return f"<section><h2>{ad}</h2><div class=t style='background:{bg}'><div class=u>16:35</div>{ust}<div class=r>{al}{ik}</div><div class=g>{'<i></i>'*8}</div></div></section>"
sy='#000';mv='linear-gradient(160deg,#5b7f9c,#2a4560 55%,#1b2c42)'
C="<meta charset=utf8><style>body{margin:0;background:#fff;font-family:Inter;color:#111}text{font-family:Inter;font-variant-numeric:tabular-nums}main{display:flex;gap:30px;padding:30px;width:max-content}h2{font-size:21px;text-align:center;margin:0 0 14px}.w{border-radius:24px;display:block}.t{width:390px;height:640px;border-radius:46px;box-sizing:border-box;padding:22px 26px;display:flex;flex-direction:column;gap:22px}.u{color:#fff;font:600 17px Inter}.r{display:flex;gap:22px}.g{display:grid;grid-template-columns:repeat(4,60px);justify-content:space-between;row-gap:22px;margin-top:4px}.g i{width:60px;height:60px;border-radius:15px;background:#ffffff24}</style>"
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1320,'height':740},device_scale_factor=2)
    g.set_content(C+'<main>'+tel('1. Kemerli Pencereler',sy,pencere(),tekkemer(),tekkemer(10,'Öğle','13:11','1:42:18'))+tel('2. Hilal',mv,hilal(),hilalk(),madalyon())+tel('1 Numara, Renkli Duvar Kâğıdında',mv,pencere(),tekkemer(),madalyon())+'</main>');g.wait_for_timeout(1200);g.screenshot(path='Sekilli Widget.png',full_page=True)
