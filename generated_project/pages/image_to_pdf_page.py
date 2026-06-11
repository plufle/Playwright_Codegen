from playwright.sync_api import Page
import allure

class ImageToPdfPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Locators
        self.page_heading = page.get_by_role("heading", name="JPG to PDF")
        self.select_images_link = self.file_input = page.locator("input[type='file']")
        self.convert_button = page.get_by_role("button", name="Convert to PDF")
        self.success_message = page.get_by_role("heading", name="The images have been")

    def navigate_to_converter(self):
        """Navigate to the JPG to PDF converter page."""
        self.page.goto("https://www.ilovepdf.com/jpg_to_pdf")

    @allure.step("Upload JPG image file")
    def upload_image(self, file_path: str):
        """Upload a JPG image file for conversion."""
        self.select_images_link.set_input_files(file_path)

    @allure.step("Click convert button")
    def convert_to_pdf(self):
        """Click the convert button to start PDF conversion."""
        self.convert_button.click()

    @allure.step("Verify conversion success message")
    def verify_conversion_success(self):
        """Verify that the success message is displayed after conversion."""
        return self.success_message.is_visible()
