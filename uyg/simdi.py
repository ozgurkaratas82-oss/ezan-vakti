s=open('uyg/sekil.py').read();exec(s[:s.index("with P() as p:")])
w_=open('uyg/wgor.py').read();ns={};exec(w_[:w_.index("def tel(")],ns)
T[:]=[11,3,4,5,1,12];O.update({11:.355,3:.5,4:.48,5:.5,1:.385,12:.5})
for n in T:IM[n]=b(f'temalar/{n}.jpg')
K='2:41:34'
pen=pencere(2).replace('1:15:40',K);tek=tekkemer(4,'Öğle','13:11',K)
ic=b('temalar/simge180.png','png');dv=b('temalar/2.jpg')
sim=lambda:f"<div class=g><span><img src='{ic}'><em>Ezan Vakti</em></span>"+'<i></i>'*7+"</div>"
def telefon(ad,bg,o,k):return f"<section><h2>{ad}</h2><div class=dis><div class=t style='background:{bg}'><div class=ust><b>10:29</b><span class=ada></span><b class=pil><u></u></b></div>{o}<div class=r>{k}<div class=g2>{'<i></i>'*4}</div></div>{sim()}<div class=dok>{'<i></i>'*4}</div></div></div></section>"
kt=lambda b,sy:ns['w'](b,sy,2,4,K)
CSS=C+"<style>.dis{padding:9px;border-radius:62px;background:linear-gradient(135deg,#8d8a84,#34332f 30%,#5f5c56 70%,#23221f);box-shadow:0 24px 50px #0005}.t{height:844px;border-radius:54px;position:relative;gap:20px;padding:16px 26px}.ust{display:flex;justify-content:space-between;align-items:center;color:#fff;font-size:17px;height:36px;padding:0 10px}.ada{width:112px;height:32px;border-radius:20px;background:#000}.pil{width:26px;height:13px;border:1.5px solid #fff;border-radius:4px;padding:1.5px;box-sizing:border-box}.pil u{display:block;width:75%;height:100%;background:#fff;border-radius:1.5px}.g2{display:grid;grid-template-columns:60px 60px;gap:20px 26px;align-content:center;width:158px;justify-content:center}.g2 i,.dok i{width:60px;height:60px;border-radius:15px;background:#ffffff24}.g span{width:60px;text-align:center;color:#fff}.g img{width:60px;height:60px;border-radius:15px;display:block}.g em{font:500 11.5px Inter;white-space:nowrap;margin-left:-1px}.dok{position:absolute;left:14px;right:14px;bottom:14px;height:88px;border-radius:36px;background:#ffffff1c;display:flex;justify-content:space-around;align-items:center}.t>.w,.r>.w{box-sizing:border-box}div.w{border-radius:24px;padding:12px;display:flex;flex-direction:column;color:#fff;overflow:hidden}.w s{flex:1}</style>"
mv=f"linear-gradient(#0a142880,#0a1428b0),url({dv}) 38% 0/auto 100%"
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1360,'height':960},device_scale_factor=2)
    g.set_content(CSS+"<main>"+telefon('Resimli',mv,kt('o',0),kt('k',0))+telefon('Siyah',mv,kt('o',1),kt('k',1))+telefon('Kemerli','#000',pen,tek)+"</main>");g.wait_for_timeout(1300);g.screenshot(path='Telefonda Widget.png',full_page=True)
