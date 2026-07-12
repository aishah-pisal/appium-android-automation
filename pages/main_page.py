from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class MainPage(BasePage):
    """Page object for the app's home/product-listing screen; verifies load state and opens the side menu."""

    # app's first screen title "Product"
    TITLE = (AppiumBy.ACCESSIBILITY_ID, "title")

    # the burger icon
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")

    def is_loaded(self):
        return self.find(self.TITLE).is_displayed()
    
    def open_menu(self):
        self.find(self.MENU_BUTTON).click()
        