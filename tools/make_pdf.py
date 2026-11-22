from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--allow-file-access-from-files'])
    pg = b.new_page()
    pg.goto("file:///workspace/myall-creek-case/tools/handout.html"); pg.wait_for_timeout(500)
    pg.pdf(path="/workspace/myall-creek-case/handout/myall-creek-qr-handout-A4.pdf", format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
