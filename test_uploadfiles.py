import pytest
from playwright.sync_api import Page, expect


@pytest.mark.skip
def test_upload_single_file(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    page.locator("#singleFileInput").set_input_files("UploadFiles/Test1.txt")
    page.locator("button:has-text('Upload Single File')").click()
    msg = page.locator("#singleFileStatus")
    expect(msg).to_contain_text("Test1.txt")
    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_upload_multiple_files(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    files = ["UploadFiles/Test1.txt", "UploadFiles/Test2.txt"]
    page.locator("#multipleFilesInput").set_input_files(files)

    page.locator("button:has-text('Upload Multiple Files')").click()
    msg = page.locator("#multipleFilesStatus")
    expect(msg).to_contain_text("Test1.txt")
    expect(msg).to_contain_text("Test2.txt")
    page.wait_for_timeout(5000)


def test_upload_file_demosite(page: Page):
    page.goto("https://davidwalsh.name/demo/multiple-file-upload.php")
    files = ["UploadFiles/Test1.txt", "UploadFiles/Test2.txt"]
    page.locator("#filesToUpload").set_input_files(files)

    uploaded_files = page.locator("#fileList li").all_inner_texts()
    for file in uploaded_files:
        print(file)

    page.wait_for_timeout(5000)
