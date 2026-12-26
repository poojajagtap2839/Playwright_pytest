from playwright.sync_api import Page, expect
import pytest


@pytest.mark.skip
def test_simple_dialog(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # Register an event before clicking button
    page.on("dialog", lambda dialog: dialog.accept())
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click()
    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_confirmation_dialog(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # page.on("dialog", lambda dialog: dialog.accept())
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.wait_for_timeout(4000)
    page.locator("#confirmBtn").click()

    output_msg = page.locator("#demo").inner_text()
    # expect(page.locator("#demo")).to_have_text("You pressed OK!")
    expect(page.locator("#demo")).to_have_text("You pressed Cancel!")
    page.wait_for_timeout(5000)


def test_prompt_dialog(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # page.on("dialog", lambda dialog: dialog.accept("Pooja"))
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.wait_for_timeout(4000)
    page.locator("#promptBtn").click()

    output_msg = page.locator("#demo").inner_text()
    # expect(page.locator("#demo")).to_have_text("Hello Pooja! How are you today?")
    expect(page.locator("#demo")).to_have_text("User cancelled the prompt.")

    page.wait_for_timeout(5000)

