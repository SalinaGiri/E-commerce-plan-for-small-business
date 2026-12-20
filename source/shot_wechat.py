"""Capture the WeChat Pay notification-handling rules used as Figure 6."""
from playwright.sync_api import sync_playwright
JS = "for (const e of document.querySelectorAll('*')) { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') e.style.display = 'none'; }"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900}, locale="zh-CN")
    pg.goto("https://pay.weixin.qq.com/doc/v3/merchant/4012791861", timeout=60000, wait_until="networkidle")
    pg.wait_for_timeout(3000)
    print(pg.url, "|", pg.title())
    loc = pg.get_by_text("2.3、微信支付回调处理机制说明").first
    loc.scroll_into_view_if_needed(); pg.wait_for_timeout(1000)
    pg.evaluate(JS); pg.wait_for_timeout(500)
    box = loc.bounding_box()
    pg.screenshot(path="shot_wechat.png", clip={"x": 300, "y": box["y"] - 20, "width": 950, "height": 270})
    b.close()
