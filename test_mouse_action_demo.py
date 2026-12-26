from playwright.sync_api import Page, expect


def test_mouse_action_demo(page: Page):
    page.goto("https://demo.guru99.com/test/drag_drop.html")
    source1 = page.locator("#credit2")
    target1 = page.locator("#bank").nth(0)
    source1.drag_to(target1)

    source2 = page.locator("#fourth").nth(0)
    target2 = page.locator("#amt7")
    source2.drag_to(target2)

    source3 = page.locator("#credit1")
    target3 = page.locator("#loan")
    source3.drag_to(target3)

    source4 = page.locator("#fourth").nth(1)
    target4 = target2 = page.locator("#amt8")
    source4.drag_to(target4)

    msg = page.locator(".table4_result a").inner_text()
    print("Message printed on page: ", msg)
    expect(page.locator(".table4_result a")).to_have_text("Perfect!")
    page.wait_for_timeout(5000)
