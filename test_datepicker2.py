from playwright.sync_api import Page, expect


def select_date(page, dd, mmm, yyyy):
    dropdown_month = page.locator(".ui-datepicker-month")
    dropdown_month.click()
    dropdown_month.select_option(mmm)

    dropdown_year = page.locator(".ui-datepicker-year")
    dropdown_year.click()
    dropdown_year.select_option(yyyy)

    all_dates = page.locator(".ui-datepicker-calendar td").all()
    for dt in all_dates:
        if dd == dt.inner_text():
            dt.click()
            break


def test_date_picker2(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # MMM YYYY values in dropdown
    date, month, year = "28", "Mar", "2030"
    text_date = page.locator("#txtDate")

    text_date.click()
    select_date(page, date, month, year)
    expect(text_date).to_have_value("28/03/2030")

    page.wait_for_timeout(5000)
