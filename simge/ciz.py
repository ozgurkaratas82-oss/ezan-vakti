import math
from playwright.sync_api import sync_playwright as P
from PIL import Image
D='''<defs><linearGradient id="al" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".3" stop-color="#f0c460"/><stop offset=".55" stop-color="#b97a1c"/><stop offset=".75" stop-color="#ffe49a"/><stop offset="1" stop-color="#9a5f12"/></linearGradient>
<linearGradient id="ad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffefb5"/><stop offset=".5" stop-color="#e2aa44"/><stop offset="1" stop-color="#8d5510"/></linearGradient>
<linearGradient id="yan" x1="0" x2="1"><stop offset="0" stop-color="#7a470c"/><stop offset=".3" stop-color="#ffe7a4"/><stop offset=".6" stop-color="#d79a35"/><stop offset="1" stop-color="#6b3d0a"/></linearGradient>
<radialGradient id="kub" cx=".35" cy=".25" r=".95"><stop offset="0" stop-color="#fff3c8"/><stop offset=".35" stop-color="#eab858"/><stop offset=".75" stop-color="#a5681a"/><stop offset="1" stop-color="#5d3407"/></radialGradient>
<radialGradient id="gece" cx=".5" cy=".32" r=".85"><stop offset="0" stop-color="#1f5a8c"/><stop offset=".45" stop-color="#0e2c55"/><stop offset="1" stop-color="#050d22"/></radialGradient>
<radialGradient id="zum" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#17806f"/><stop offset=".5" stop-color="#084a45"/><stop offset="1" stop-color="#021a1c"/></radialGradient>
<linearGradient id="safak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1546"/><stop offset=".45" stop-color="#7a2f63"/><stop offset=".72" stop-color="#f08a4b"/><stop offset="1" stop-color="#ffd88a"/></linearGradient>
<radialGradient id="isik"><stop offset="0" stop-color="#ffe9ac" stop-opacity=".95"/><stop offset=".35" stop-color="#ffc766" stop-opacity=".4"/><stop offset="1" stop-color="#ffb84d" stop-opacity="0"/></radialGradient>
<filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".6"/></filter><filter id="p" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter></defs>'''
hil=lambda x,y,r,rot=-25,f='url(#al)':f'<g transform="translate({x} {y}) rotate({rot})"><path d="M{r*.42} {-r*.9}A{r} {r} 0 1 0 {r*.42} {r*.9}A{r*.78} {r*.78} 0 1 1 {r*.42} {-r*.9}Z" fill="{f}" stroke="#fff2c2" stroke-opacity=".55" stroke-width="{max(1.5,r*.014)}"/></g>'
def minare(x,y,w,h,f='url(#yan)'):
    s=f'<path d="M{x-w*.62} {y+w*2.6}L{x} {y-w*1.4}L{x+w*.62} {y+w*2.6}Z" fill="url(#ad)"/><rect x="{x-w/2}" y="{y+w*2.6}" width="{w}" height="{h}" fill="{f}"/>'
    for k in (.24,.5):
        Y=y+w*2.6+h*k;s+=f'<path d="M{x-w} {Y}h{2*w}l{-w*.42} {w*.75}h{-w*1.16}z" fill="{f}"/><rect x="{x-w*1.06}" y="{Y-w*.34}" width="{w*2.12}" height="{w*.38}" rx="3" fill="url(#ad)"/>'
    return s+f'<path d="M{x} {y-w*1.4}v{-w*.7}" stroke="#ffe49a" stroke-width="4"/>'
def kubbe(x,y,r,f='url(#kub)'):return f'<path d="M{x-r} {y}C{x-r} {y-r*.75} {x-r*.35} {y-r*.98} {x} {y-r*1.12}C{x+r*.35} {y-r*.98} {x+r} {y-r*.75} {x+r} {y}Z" fill="{f}"/>'
def cami(x,y,o,mf='url(#yan)'):
    s=f'<g transform="translate({x} {y}) scale({o})" filter="url(#g)">'+minare(-235,-330,26,330,mf)+minare(235,-330,26,330,mf)
    s+=kubbe(-120,-40,78)+kubbe(120,-40,78)+f'<rect x="-128" y="-128" width="256" height="60" fill="{mf}"/>'+''.join(f'<rect x="{-112+i*32}" y="-116" width="16" height="36" rx="8" fill="#ffe9a8"/>' for i in range(8))+kubbe(0,-126,136)
    s+='<path d="M0 -278v-34" stroke="#ffe49a" stroke-width="6"/>'+hil(2,-330,21,-90)+f'<rect x="-205" y="-44" width="410" height="112" fill="{mf}"/><rect x="-212" y="-52" width="424" height="14" rx="4" fill="url(#ad)"/>'
    for i in range(5):
        X=-150+i*75;s+=f'<path d="M{X-23} 68V14Q{X-23} -8 {X} -24Q{X+23} -8 {X+23} 14V68Z" fill="#3a1d05"/><path d="M{X-16} 68V17Q{X-16} -1 {X} -13Q{X+16} -1 {X+16} 17V68Z" fill="#ffcf73"/>'
    return s+'</g>'
yil=lambda x,y,r:f'<path d="{"M"+"L".join(f"{x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5):.1f} {y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5):.1f}" for i in range(10))}Z" fill="url(#al)"/>'
# 1 hilalin kucağında cami
a='<rect width="1024" height="1024" fill="url(#gece)"/><circle cx="512" cy="500" r="430" fill="url(#isik)" opacity=".6"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x,y,r in [(760,150,5),(860,270,4),(690,90,3),(905,150,3),(120,860,3),(930,520,3)])+f'<g filter="url(#g)">{hil(500,512,400,-32)}</g>'+cami(590,650,.92)
# 2 vakit kadranı
b='<rect width="1024" height="1024" fill="url(#zum)"/><g filter="url(#g)"><circle cx="512" cy="512" r="405" fill="none" stroke="url(#al)" stroke-width="58"/><circle cx="512" cy="512" r="368" fill="#04262a"/><circle cx="512" cy="512" r="368" fill="url(#gece)"/></g>'
for i in range(48):
    q=i*math.pi/24;b+=f'<circle cx="{512+405*math.sin(q):.1f}" cy="{512-405*math.cos(q):.1f}" r="{9 if i%8 else 0}" fill="#6b3d0a"/>'
for i in range(6):b+=f'<g transform="rotate({i*60} 512 512)"><path d="M512 60l30 47-30 47-30-47z" fill="#0fb39a" stroke="#fff0b8" stroke-width="7"/></g>'
b+='<clipPath id="k"><circle cx="512" cy="512" r="368"/></clipPath><g clip-path="url(#k)"><circle cx="512" cy="560" r="360" fill="url(#isik)" opacity=".75"/>'+cami(512,745,1.0)+'<rect x="100" y="808" width="824" height="120" fill="#4d2a06"/></g>'+hil(512,268,58,-28)
# 3 şafakta tek kubbe: kapı kemeri
kem='M212 930V470C212 330 350 250 512 110C674 250 812 330 812 470V930Z'
c=f'<rect width="1024" height="1024" fill="#101d47"/><rect width="1024" height="1024" fill="url(#gece)"/><g opacity=".22" fill="none" stroke="#ffd98a" stroke-width="5">'+''.join(f'<g transform="translate({x} {y})"><rect x="-52" y="-52" width="104" height="104"/><rect x="-52" y="-52" width="104" height="104" transform="rotate(45)"/></g>' for x in range(0,1100,148) for y in range(0,1100,148))+f'</g><clipPath id="m"><path d="{kem}"/></clipPath><g filter="url(#g)"><path d="{kem}" fill="url(#safak)" stroke="url(#al)" stroke-width="64" stroke-linejoin="round"/></g><g clip-path="url(#m)"><path d="{kem}" fill="url(#safak)"/><circle cx="512" cy="690" r="330" fill="url(#isik)"/>'+hil(512,345,82,-28)+cami(512,850,.98)+f'</g><path d="{kem}" fill="none" stroke="#fff1bd" stroke-opacity=".7" stroke-width="5" stroke-linejoin="round"/>'
L=[]
with P() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1024,'height':1024})
    for n,s in enumerate([a,b,c],1):
        g.set_content(f'<style>body{{margin:0}}svg{{display:block}}</style><svg width="1024" height="1024" viewBox="0 0 1024 1024">{D}{s}</svg>');g.screenshot(path=f'simge/{n}.png')
    import base64
    d=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'simge/{n}.png','rb').read()).decode()
    ad=['1. Hilal ve Cami','2. Vakit Kadranı','3. Saray Kapısı']
    H='<meta charset=utf8><style>body{margin:0;width:1200px;background:#fff;font:600 22px Inter,sans-serif;text-align:center}main{display:flex;gap:30px;padding:34px;justify-content:center}section{width:350px}.b{width:340px;border-radius:76px;box-shadow:0 14px 34px #0005}.t{display:flex;gap:22px;justify-content:center;align-items:end;margin-top:22px;background:linear-gradient(140deg,#31506f,#121a2e);border-radius:26px;padding:20px;color:#fff;font-size:12px;font-weight:500}.t img{display:block;width:64px;border-radius:15px;margin-bottom:5px}p{margin:0 0 16px}</style><main>'+''.join(f'<section><p>{ad[i]}</p><img class=b src="{d(i+1)}"><div class=t><span><img src="{d(i+1)}">Ezan Vakti</span></div></section>' for i in range(3))+'</main>'
    g=br.new_page(viewport={'width':1200,'height':600},device_scale_factor=1.6);g.set_content(H);g.wait_for_timeout(300);g.screenshot(path='Simge Onerileri.png',full_page=True)
