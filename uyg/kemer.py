import re
s=open('uyg/sekil.py').read();s=s[:s.index("with P() as p:")]
exec(s)
ok=lambda t:f"<p>{t}</p>"
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1200,'height':620},device_scale_factor=2)
    g.set_content(C+"<style>body{background:#000;color:#fff}main{align-items:center;gap:50px;padding:40px}p{font:600 20px Inter;text-align:center;margin:18px 0 0}</style><main><section>"+pencere().replace('width="338" height="158"','width="800" height="374"')+ok('Orta Boy: Her Vakte Bir Pencere, Sıradaki Vakit Parlar')+"</section><section>"+tekkemer().replace('width="158" height="158"','width="330" height="330"')+ok('Küçük Boy: Tek Pencere')+"</section></main>");g.wait_for_timeout(1000);g.screenshot(path='Kemerli Widget Yakindan.png',full_page=True)
