from playwright.sync_api import Page, expect


def test_login_page(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    expect(page).to_have_url("https://testautomationpractice.blogspot.com/")
    print("Url of page: ", page.url)

    expect(page).to_have_title("Automation Testing Practice")
    print("Title of the page: ", page.title())

    page.wait_for_timeout(5000)
