from playwright.sync_api import Page, expect


def test_download_files(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    page.locator("#generateTxt").click()
    page.on("download", lambda download: download.save_as("Downloads/DemoTxtFile"))
    page.locator("#txtDownloadLink").click()

    page.locator("#generatePdf").click()
    page.on("download", lambda download: download.save_as("Downloads/DemoPdfFile"))
    page.locator("#pdfDownloadLink").click()
    page.wait_for_timeout(4000)






