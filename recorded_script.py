import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.ilovepdf.com/jpg_to_pdf")
    page.locator("#workArea").click()
    page.get_by_role("link", name="Select JPG images").click()
    page.get_by_role("link", name="Select JPG images").set_input_files("IMG20260606090447.jpg")
    with page.expect_download() as download_info:
        page.get_by_role("button", name="Convert to PDF").click()
    download = download_info.value
    expect(page.locator("body")).to_match_aria_snapshot("- heading \"The images have been converted to PDF\" [level=1]\n- link \"back\":\n  - /url: https://www.ilovepdf.com/jpg_to_pdf\n  - img \"back\"\n- link \"Download PDF\":\n  - /url: https://api2-c-in.ilovepdf.com/v1/download/98xv4c2rs389w9c4tscvzAr56hrcbftnf6kw87sn8qx66483Axbw4htyl3yj1w4kst8066t08mgk75mkfdh5fnffgw2qnqgprtv72vm2lszfp4j8h1qvqf0y72xnm57v72m3m7xgz38vm9v3c4tsAxt4rng90c83ylhw1wrkbxmqk3wxwttq\n- img\n- img\n- img\n- img")

    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
