from playwright.sync_api import Page, expect


def select_date(page, target_date, target_month, target_year, is_future):
    while True:
        current_month = page.locator(".ui-datepicker-month").text_content()
        current_year = page.locator(".ui-datepicker-year").text_content()

        if target_month == current_month and target_year == current_year:
            break
        if is_future is True:
            page.locator("a[data-handler='next']").click()
        else:
            page.locator("a[data-handler='prev']").click()

    all_dates = page.locator(".ui-datepicker-calendar td").all()
    for dt in all_dates:
        if dt.inner_text() == target_date:
            dt.click()
            break


def test_date_picker(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    date_value = page.locator("#datepicker")
    date = "28"
    month = "March"
    year = "2027"
    is_future = True

    date_value.click()
    select_date(page, date, month, year, is_future)

    expect(date_value).to_have_value("03/28/2027")

    page.wait_for_timeout(5000)
