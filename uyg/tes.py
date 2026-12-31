from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2.5,timezone_id='Europe/Istanbul');c.add_init_script("localStorage.getItem('ezan.kisi')||localStorage.setItem('ezan.kisi','{\"ad\":\"D\"}');localStorage.getItem('ezan.bayan')||localStorage.setItem('ezan.bayan','false')");g=c.new_page();g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda m:print(m.text[:700]) if m.type=='error' else None)
    g.goto('file:///home/claude/namaz/Ezan Vakti.html');g.wait_for_timeout(500);g.evaluate("secici.hidden=true");g.click('nav [data-k=tesbih]')
    for _ in range(9):g.locator('#tsahne').dispatch_event('click');g.wait_for_timeout(40)
    g.wait_for_timeout(1000);g.screenshot(path='uyg/tes.png',timeout=60000);g.click('#tmod [data-m=zikir]')
    g.evaluate("(()=>{for(let i=0;i<134;i++)tsahne.click()})()")
    g.wait_for_timeout(1800);print(g.evaluate("(()=>{const s=document.querySelector('#tesbih');return s.scrollHeight-s.clientHeight})()"));g.screenshot(path='uyg/zik.png',timeout=60000);g.evaluate("localStorage.setItem('ezan.bayan','true')");g.wait_for_timeout(300);g.screenshot(path='uyg/zikb.png');g.evaluate("(()=>{for(let i=0;i<754;i++)tsahne.click()})()");g.wait_for_timeout(500);g.screenshot(path='uyg/zik5.png');g.set_viewport_size({'width':375,'height':620});g.wait_for_timeout(900);g.screenshot(path='uyg/zik2.png',timeout=60000);g.click('#tmod [data-m=tesbih]');g.wait_for_timeout(700);print(g.inner_text('#tsay'));g.screenshot(path='uyg/tes2.png',timeout=60000);b.close()
