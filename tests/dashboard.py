"""Optional end-to-end test. Requires Playwright for Python and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
with sync_playwright() as automation:
    browser = automation.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1040})
    page.set_default_timeout(5000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((ROOT / "cutboard.html").as_uri())
    assert page.locator("#count").inner_text() == "5 shots"
    page.click("#play")
    page.wait_for_timeout(230)
    assert int(page.input_value("#seek")) > 0
    page.click("#reset")
    page.select_option("#sample", "1")
    page.select_option("#sample", "0")
    page.select_option("#sample", "2")
    page.locator("#list button").nth(2).click()
    assert page.locator("#cap").text_content() == "—"
    for button in ("srt", "csv", "save"):
        with page.expect_download() as d:
            page.click("#" + button)
        data = d.value.path().read_text(encoding="utf8")
        assert "tomorrow" in data
        if button == "srt":
            assert "00:00:06,000 --> 00:00:09,000" in data

    page.click("#skills")
    assert page.locator("#skill option").count() == 12
    # Intercept copy requests so the test never changes the user's clipboard.
    page.evaluate("""() => Object.defineProperty(navigator, "clipboard", {
        value: { writeText: async text => { window.testCopy = text } }
    })""")
    for index in range(12):
        page.select_option("#skill", str(index))
        path = ROOT / page.get_attribute("#read", "href")
        assert path.is_file()
        assert path.parent.name in page.inner_text("#prompt")
        page.click("#copy")
        assert page.evaluate("window.testCopy") == page.text_content("#prompt")
    for mode, prefix in [("claude", "/"), ("codex", "$"), ("chat", "Act as")]:
        page.select_option("#assistant", mode)
        page.click("#copy")
        assert page.evaluate("window.testCopy").startswith(prefix)
    page.keyboard.press("Escape")
    page.get_by_label("Edit shot 2", exact=True).click()
    page.fill("#duration", "3.75")
    page.fill("#caption", "A stranger was here.")
    page.click("#editForm button[type=submit]")
    assert "A stranger was here." in page.input_value("#script")
    assert "13.25" in page.inner_text("#time")
    page.click("#add")
    page.fill("#direction", "Wide")
    page.click("#editForm button[type=submit]")
    assert page.locator("#board .shot").count() == 6
    page.on("dialog", lambda d: d.accept())
    page.get_by_label("Edit shot 6", exact=True).click()
    page.click("#remove")
    assert page.locator("#board .shot").count() == 5

    page.click("#source")
    page.fill("#script", "0 | x | y")
    assert page.locator("#srt").is_disabled()
    page.fill("#script", "0.55 | Close | Hello\n0.35 | Hold | -")
    page.click("#cards")
    page.click("#reset")
    page.set_input_files("#file", ROOT / "assets/cutboard.png")
    page.wait_for_selector("#clear", state="visible")
    page.select_option("#ratio", "tall")
    assert page.get_attribute("#preview", "width") == "720"
    with page.expect_download() as d:
        page.click("#video")
    assert d.value.path().stat().st_size > 1000
    assert d.value.suggested_filename == "cutboard.webm"
    page.click("#clear")
    page.select_option("#ratio", "square")
    assert page.get_attribute("#preview", "width") == "1080"
    page.click("#video")
    page.click("#cancel")
    assert "cancelled" in page.inner_text("#msg")
    for width in [375, 768, 1024, 1440]:
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.goto((ROOT / "index.html").as_uri())
    page.click("#channels button:first-child")
    page.evaluate("""() => Object.defineProperty(navigator, "clipboard", {
        value: { writeText: async text => { window.testCopy = text } }
    })""")
    for mode, prefix in [("claude", "/pov-story"), ("codex", "$pov-story"), ("chat", "Act as")]:
        page.select_option("#assistant", mode)
        page.click("#copy")
        assert page.evaluate("window.testCopy").startswith(prefix)
    page.click("a[href='cutboard.html#new']")
    assert page.input_value("#script") == ""
    assert page.locator("#script").is_visible()
    page.fill("#script", "2 | Doorway | Hello\n1 | Pause | -")
    assert page.inner_text("#count") == "2 shots"
    browser.close()
    assert not errors, errors
    print("Cutboard playback, prompts, editing, exports, stills and responsive layout passed.")
