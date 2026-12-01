"""Run with Python Playwright and Edge installed, from any working directory."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parent / "index.html").as_uri()
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel="msedge")
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True,
                            is_mobile=True, device_scale_factor=3)
    page.goto(url)
    cdp = page.context.new_cdp_session(page)

    def card(ch):
        page.evaluate("ch => location.hash = KANJI_DATA.find(item => item.kanji === ch).id", ch)
        page.locator(f'[data-write="{ch}"]').click()

    def draw(points):
        screen = page.locator("#pen-pad").evaluate("""(pad, points) => points.map(([x,y]) => {
          const p = new DOMPoint(x,y).matrixTransform(pad.getScreenCTM());
          return {x:p.x, y:p.y};
        })""", points)
        for i, point in enumerate(screen):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchMove" if i else "touchStart",
                                                   "touchPoints": [point]})
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})

    def saved():
        return page.locator("#pen-saved .pen-ok").count()

    card("\u4e00")
    for wrong in [[(92,51),(16,57)], [(16,57),(16,90)], [(16,57)]]:
        draw(wrong)
        assert saved() == 0 and page.locator(".pen-bad").count() == 1
    page.locator("#pen-hint").click()
    draw([(16+i, 57-6*i/76 + (0 if i in (0,76) else (-1)**i)) for i in range(77)])
    print("One jittered horizontal:", saved(), flush=True)
    assert saved() == 1
    page.locator("#pen-finish").click()
    card("\u767d")
    draw([(55,11),(52,16),(49,20),(44,25)])
    assert saved() == 1
    print("Short stroke, hint then completion, reversed/perpendicular/tap rejection passed")
    page.locator("#pen-close").click()

    for level in ["N5", "N4", "N3", "N2", "N1"]:
        page.goto(url + "#test")
        page.locator(f'[data-level="{level}"]').click()
        page.locator('[data-kind="writing"]').click()
        for hinted in [False, True]:
            launch = page.locator("[data-exam-pen]")
            kanji = launch.get_attribute("data-write")
            # A cached single-stroke fixture makes CDN availability irrelevant.
            page.evaluate("""ch => localStorage.setItem('haru-kanji.svg.20260714.'+ch,
                          JSON.stringify(['M30 40 L45 45']))""", kanji)
            launch.click()
            if hinted:
                page.locator("#pen-hint").click()
            while page.locator("#pen-guide .pen-now").count():
                points = page.locator("#pen-guide .pen-now").evaluate("""p =>
                    Array.from({length:12}, (_,i) => {
                      const q=p.getPointAtLength(p.getTotalLength()*i/11);
                      return [q.x,q.y];
                    })""")
                before = saved()
                draw(points)
                assert saved() == before + 1
            page.locator("#pen-finish").click()
            result = page.locator(".test-feedback strong").inner_text()
            assert result == ("힌트로 완성했어요." if hinted else "정답이에요!")
            records = page.evaluate("JSON.parse(localStorage['haru-kanji.study.v1']).mistakes")
            assert any(r["term"] == kanji and r["status"] == "assisted" for r in records) == hinted
            page.locator('[data-exam="next"]').click()
        print(level, "independent and assisted scores, review record passed")
        page.reload()
    browser.close()

