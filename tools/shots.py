import sys
from playwright.sync_api import sync_playwright
base = "file:///workspace/myall-creek-case/"
out = "/workspace/myall-creek-case/screenshots/"
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--allow-file-access-from-files'])
    def page(w, h, scale=1, mobile=False):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale, is_mobile=mobile, has_touch=mobile)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        return pg
    def overflow(pg, tag):
        sw = pg.evaluate("document.documentElement.scrollWidth"); cw = pg.evaluate("document.documentElement.clientWidth")
        if sw > cw + 1: errs.append(f"{tag}: horizontal overflow {sw}>{cw}")
    for name, w, h, sc, mob in [("phone", 390, 844, 2, True), ("desktop", 1280, 800, 1, False), ("projector", 1920, 1080, 1, False)]:
        pg = page(w, h, sc, mob)
        for tab in ["notebook", "case", "finding", "sleuth", "deeptime"]:
            pg.goto(base + "index.html#" + tab); pg.wait_for_timeout(400)
            overflow(pg, f"{name} {tab}")
            pg.screenshot(path=f"{out}{name}-{tab}.png", full_page=(tab != "case" or name != "projector"))
        # witness card + map close-ups
        pg.goto(base + "index.html#case"); pg.wait_for_timeout(300)
        pg.locator(".place-time").screenshot(path=f"{out}{name}-place-time.png")
        pg.locator("#w-anderson").screenshot(path=f"{out}{name}-witness-anderson.png")
        # tap to enlarge
        pg.locator("#w-brisbane .portrait-zoom").click(); pg.wait_for_timeout(300)
        pg.screenshot(path=f"{out}{name}-lightbox.png")
        pg.keyboard.press("Escape")
        # presenter
        pp = page(w, h, sc, mob)
        pp.goto(base + "present.html"); pp.wait_for_timeout(300)
        n = pp.locator(".slide").count()
        for k in range(1, n + 1):
            pp.goto(base + f"present.html#{k}"); pp.wait_for_timeout(250)
            pp.evaluate("1")
            if k in (1, 2, 3, 6, 8, 11, 13) or name == "projector":
                pp.screenshot(path=f"{out}{name}-present-{k:02d}.png")
            overflow(pp, f"{name} present {k}")
        pp.goto(base + "present.html#8"); pp.wait_for_timeout(250)
        pp.locator(".slide.on .reveal-btn").click(); pp.wait_for_timeout(200)
        pp.screenshot(path=f"{out}{name}-present-08-source.png")
        print(name, "slides", n)
    b.close()
print("ERRORS:", errs)
