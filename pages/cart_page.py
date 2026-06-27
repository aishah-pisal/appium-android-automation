from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CartPage(BasePage):
    ITEM_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    ITEM_QTY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
    PROCEED = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")

    def get_item_title(self):
        return self.find(self.ITEM_TITLE).text

    def get_item_quantity(self):
        return self.find(self.ITEM_QTY).text
    
    def proceed_to_checkout(self):
        self.find(self.PROCEED).click()