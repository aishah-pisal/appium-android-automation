from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CatalogPage(BasePage):
    """Page object for the product catalog grid; selects products to open their detail screens."""

    PRODUCTS = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productIV")

    def open_first_product(self):
        # all product tiles share this id; take the first
        self.find(self.PRODUCTS)            # wait until at least one exists
        products = self.driver.find_elements(*self.PRODUCTS)
        products[0].click()