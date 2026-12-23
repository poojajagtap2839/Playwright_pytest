from playwright.sync_api import Page, expect


def test_locate_elements(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("#name").fill("Pooja Jagtap")
    page.locator("#email").fill("abc@gmail.com")
    page.locator("#phone").fill("7286499499")
    page.get_by_label("Address:").fill("Hadapsar, Pune")
    page.locator("#female").check()
    page.locator("#country").select_option(index=9)

    # Select multiple checkboxes
    days= ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
    checkboxes = [page.get_by_label(day) for day in days]
    for checkbox in checkboxes:
        checkbox.check()
        expect(checkbox).to_be_checked()

    # Unselect particular checkboxes
    for checkbox in checkboxes[-3:]:
        checkbox.uncheck()
        expect(checkbox).not_to_be_checked()

    # select by index
    indexes =[5]
    for i in indexes:
        checkboxes[i].check()
        expect(checkboxes[i]).to_be_checked()

    page.wait_for_timeout(5000)
