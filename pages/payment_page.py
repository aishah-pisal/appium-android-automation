from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class PaymentPage(BasePage):
    """Page object for the payment details screen; verifies load state and submits card information."""

    TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/enterPaymentTitleTV")
    FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    CARD_NUMBER = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    EXPIRATION = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
    SECURITY_CODE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")
    REVIEW_ORDER = (AppiumBy.ACCESSIBILITY_ID,
                    "Saves payment info and launches screen to review checkout data")

    def is_loaded(self):
        return self.find(self.TITLE).is_displayed()

    def enter_payment(self, name, card, expiry, cvv):
        self.find(self.FULL_NAME).send_keys(name)
        self.find(self.CARD_NUMBER).send_keys(card)
        self.find(self.EXPIRATION).send_keys(expiry)
        self.find(self.SECURITY_CODE).send_keys(cvv)
        self.find(self.REVIEW_ORDER).click()