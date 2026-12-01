"""Mobile writing lookup regression. Requires Python Playwright and Microsoft Edge."""
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="msedge")
    page = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True,
                            has_touch=True, device_scale_factor=3)
    page.goto((Path(__file__).resolve().parent / "index.html").as_uri() + "#home")
    page.locator('[data-level="N5"]').click()
    expect(page.locator("#quick-search")).not_to_be_visible()
    page.set_viewport_size({"width": 820, "height": 844})
    page.locator('#quick-search input').fill("날 일")
    page.locator('#quick-search input').press("Enter")
    expect(page.locator("#results .dict-card").first).to_contain_text("日")
    page.set_viewport_size({"width": 390, "height": 844})
    page.locator('[data-level="N1"]').click()
    page.locator('[data-tab="test"]').first.click()
    prefs = page.evaluate("localStorage.getItem('haru-kanji.level.v1')")
    progress = page.evaluate("localStorage.getItem('haru-kanji.study.v1')")
    query = page.locator("#writing-query")
    pad = page.locator("#pen-dialog")
    for term in ("日", "날 일"):
        query.tap()
        expect(query).to_be_focused()
        query.fill(term)
        first = page.locator("#writing-results button").first
        expect(first).to_have_attribute("data-write", "日")
        if term == "日":
            first.tap()
        else:
            query.dispatch_event("keydown", {"key": "Enter", "isComposing": True})
            expect(pad).not_to_be_visible()
            query.press("Enter")
        expect(pad).to_be_visible()
        expect(page.locator("#pen-heading")).to_contain_text("日")
        page.locator("#pen-hint").click()
        if term == "日":
            page.go_back()
        else:
            page.locator("#pen-finish").click()
        expect(pad).not_to_be_visible()
        expect(query).to_have_value(term)
        expect(first).to_be_focused()
    assert page.evaluate("localStorage.getItem('haru-kanji.level.v1')") == prefs
    assert page.evaluate("localStorage.getItem('haru-kanji.study.v1')") == progress
    query.fill("zzzzzz")
    expect(page.locator("#writing-results")).to_contain_text("검색 결과가 없어요")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator('[data-kind="writing"]').click()
    expect(query).to_have_count(0)
    expect(page.locator(".test-meta")).to_contain_text("N1")
    expect(page.locator(".test-meta")).to_contain_text("1 / 10")
    exam_char = page.locator("[data-exam-pen]").get_attribute("data-write")
    page.locator('[data-exam="skip"]').click()
    page.locator('[data-exam="next"]').click()
    expect(page.locator(".test-meta")).to_contain_text("2 / 10")
    page.locator('[data-tab="review"]').first.click()
    expect(page.locator(".mistake-list")).to_contain_text(exam_char)
    page.reload()
    expect(page.locator('[data-level="N1"]')).to_have_attribute("aria-pressed","true")
    expect(page.locator(".mistake-list")).to_contain_text(exam_char)
    browser.close()
    print("PASS: dictionary, cross-level lookup, touch, Enter/IME, Back, grade and notebook")

