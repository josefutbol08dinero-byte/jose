import asyncio, time, subprocess, sys
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8123'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); await asyncio.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':720,'height':1280}); pg.on('console',lambda m:print('console',m.text)); pg.on('pageerror',lambda e:print('err',e))
        await pg.goto('http://localhost:8123/test.html'); await pg.wait_for_function('window.ready===true',timeout=60000)
        t0=time.time()
        for i in range(6):
            await pg.evaluate(f'renderFrame({i*0.1})'); png=await pg.locator('#c').screenshot(type='jpeg',quality=92)
            if i==3: open('t.jpg','wb').write(png)
        print('s/frame',(time.time()-t0)/6)
        await b.close()
    srv.kill()
asyncio.run(main())
