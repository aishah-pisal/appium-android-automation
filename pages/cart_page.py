from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CartPage(BasePage):
    """Page object for the shopping cart screen; inspects cart contents and proceeds to checkout."""

    ITEM_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    ITEM_QTY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
    PROCEED = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")

    def get_item_title(self):
        return self.get_text(self.ITEM_TITLE)

    def get_item_quantity(self):
        return self.get_text(self.ITEM_QTY)
    
    def proceed_to_checkout(self):
        self.find(self.PROCEED).click()