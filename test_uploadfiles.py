from playwright.sync_api import Page, expect


def test_upload_single_file(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    page.locator("#singleFileInput").set_input_files("UploadFiles/Test1.txt")
    page.locator("button:has-text('Upload Single File')").click()
    msg = page.locator("#singleFileStatus")
    expect(msg).to_contain_text("Test1.txt")
    page.wait_for_timeout(5000)


def test_upload_multiple_files(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    files = ["UploadFiles/Test1.txt", "UploadFiles/Test2.txt"]
    page.locator("#multipleFilesInput").set_input_files(files)

    page.locator("button:has-text('Upload Multiple Files')").click()
    msg = page.locator("#multipleFilesStatus")
    expect(msg).to_contain_text("Test1.txt")
    expect(msg).to_contain_text("Test2.txt")
    page.wait_for_timeout(5000)
