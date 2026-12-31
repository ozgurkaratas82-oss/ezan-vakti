from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();c=b.new_context(geolocation={'latitude':39.93,'longitude':32.85},permissions=['geolocation'])
    c.add_init_script("if(!localStorage.getItem('ezan.kisi')){localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.setItem('ezan.bayan','false');localStorage.setItem('ezan.konum','{\"la\":40.9,\"lo\":29.3,\"key\":\"9541\",\"var\":1}')}")
    g=c.new_page();g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(1000);print(g.evaluate("[yeniyer.hidden,localStorage['ezan.konum']]"))
    for _ in range(2):g.reload();g.wait_for_timeout(1000);print(g.evaluate("[yeniyer.hidden,localStorage['ezan.konum'],yyad.textContent]"))
    print('--- aynı akış');c=b.new_context(geolocation={'latitude':39.93,'longitude':32.85},permissions=['geolocation'])
    g=c.new_page();g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.evaluate("localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.setItem('ezan.bayan','false');localStorage.setItem('ezan.konum','{\"la\":40.9,\"lo\":29.3,\"key\":\"9541\",\"var\":1}')")
    g.reload();g.wait_for_timeout(1000);print(g.evaluate("[yeniyer.hidden,yyad.textContent]"));g.click('#yykapat');g.click('nav [data-k=daha]');g.click('[data-s=ayar]')
    for _ in range(2):g.reload();g.wait_for_timeout(1000);print(g.evaluate("[yeniyer.hidden,yyad.textContent,localStorage['ezan.konum']]"))
