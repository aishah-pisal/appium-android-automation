from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ReviewPage(BasePage):
    """Page object for the order review screen; verifies order totals and places the final order."""

    TOTAL_ITEMS = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/itemNumberTV")
    TOTAL_AMOUNT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalAmountTV")
    PLACE_ORDER = (AppiumBy.ACCESSIBILITY_ID, "Completes the process of checkout")

    def is_loaded(self):
        return self.find(self.TOTAL_AMOUNT).is_displayed()

    def place_order(self):
        self.find(self.PLACE_ORDER).click()