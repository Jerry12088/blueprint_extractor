from playwright.sync_api import sync_playwright

class Renderer:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=True)

    def render(self, url):
        page = self.browser.new_page()
        page.goto(url, wait_until='networkidle')
        html = page.content()
        page.close()
        return html

    def __del__(self):
        self.browser.close()
        self.playwright.stop()
