from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    """Page object for the shipping address entry screen; verifies load state and submits delivery details."""

    TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/checkoutTitleTV")
    FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
    ADDRESS1 = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
    CITY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
    ZIP = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
    COUNTRY = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
    TO_PAYMENT = (AppiumBy.ACCESSIBILITY_ID, "Saves user info for checkout")

    def is_loaded(self):
        return self.find(self.TITLE).is_displayed()

    def enter_shipping(self, name, address, city, zip_code, country):
        self.find(self.FULL_NAME).send_keys(name)
        self.find(self.ADDRESS1).send_keys(address)
        self.find(self.CITY).send_keys(city)
        self.find(self.ZIP).send_keys(zip_code)
        self.find(self.COUNTRY).send_keys(country)
        self.find(self.TO_PAYMENT).click()