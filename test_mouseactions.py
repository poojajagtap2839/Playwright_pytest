import pytest
from playwright.sync_api import Page, expect


@pytest.mark.skip
def test_mouse_hover(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    point_btn = page.locator(".dropbtn")
    point_btn.hover()
    mobile = page.locator(".dropdown-content a:nth-child(1)")
    mobile.hover()

    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_mouse_double_click(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    copy_btn = page.locator("button[ondblclick='myFunction1()']")
    copy_btn.dblclick()

    field2 = page.locator("#field2")
    expect(field2).to_have_value("Hello World!")
    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_mouse_right_click(page: Page):
    page.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html")
    right_clk_btn = page.locator(".context-menu-one")
    right_clk_btn.click(button="right")

    paste_btn = page.locator(".context-menu-icon-paste")
    page.on("dialog", lambda dialog: dialog.accept())
    page.wait_for_timeout(3000)
    paste_btn.click()

    page.wait_for_timeout(5000)


def test_mouse_drag_and_drop(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    source = page.locator("#draggable")
    target = page.locator("#droppable")
    source.drag_to(target)

    element_status = page.locator("#droppable p").inner_text()
    print(element_status)
    expect(page.locator("#droppable p")).to_have_text("Dropped!")

    page.wait_for_timeout(5000)




