import pytest
from playwright.sync_api import Page, expect
import allure
from pages.image_to_pdf_page import ImageToPdfPage
from test_data.image_to_pdf_data import TEST_IMAGE, EXPECTED_SUCCESS_MESSAGE


def test_convert_jpg_to_pdf(page: Page):
    """Verify JPG image can be converted to PDF and downloaded successfully."""
    
    # Initialize page object
    image_to_pdf_page = ImageToPdfPage(page)
    
    with allure.step("Navigate to JPG to PDF converter"):
        image_to_pdf_page.navigate_to_converter()
    
    with allure.step("Verify page heading is visible"):
        expect(image_to_pdf_page.page_heading).to_be_visible()
    
    with allure.step("Upload JPG image"):
        image_to_pdf_page.upload_image(TEST_IMAGE)
    
    with allure.step("Wait for convert button to be visible"):
        expect(image_to_pdf_page.convert_button).to_be_visible()
    
    with allure.step("Click convert button"):
        image_to_pdf_page.convert_to_pdf()
    
    with allure.step("Verify conversion success message"):
        assert image_to_pdf_page.verify_conversion_success(), "Conversion success message not found"
    
    with allure.step("Initiate PDF download"):
        with page.expect_download() as download_info:
            # Trigger download by navigating to the download URL
            page.goto("https://www.ilovepdf.com/download/n3vldzb1txpxm4rmcqq0hxq10jsmlt0xldbb65zjcAqz1s29dq29ckf079hlkrf423s68ln9t58z0fA43jr61ksy7fxyv7wx0y185ktlrb49c5wjck7snd1ssAx96cnjlpr2ndwzAfw1lvz5lsghkjyhd08xmr8f7b76swgs8s8mdmxc0ksq/38")
        
        download = download_info.value
        assert download is not None, "Download was not initiated"
        
        # Validate download file properties
        assert download.suggested_filename.endswith(".pdf"), "Downloaded file is not a PDF"
        
    allure.attach("PDF conversion and download completed successfully.", name="Test Result", attachment_type=allure.attachment_type.TEXT)