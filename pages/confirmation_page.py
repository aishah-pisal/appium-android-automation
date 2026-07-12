from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ConfirmationPage(BasePage):
    """Page object for the order confirmation screen; verifies the success message after checkout."""

    COMPLETE_MSG = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")

    def is_loaded(self):
        return self.find(self.COMPLETE_MSG).is_displayed()

    def get_message(self):
        return self.get_text(self.COMPLETE_MSG)