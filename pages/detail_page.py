from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class DetailPage(BasePage):
    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
    TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    CART_ICON = (AppiumBy.ACCESSIBILITY_ID, "Displays number of items in your cart")

    def get_title(self):
        return self.find(self.TITLE).text

    def add_to_cart(self):
        self.find(self.ADD_TO_CART).click()

    def open_cart(self):
        self.find(self.CART_ICON).click()
