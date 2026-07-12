from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Page object for the Login screen; enters credentials and submits the login form."""

    USERNAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    PASSWORD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    LOGIN_BTN = (AppiumBy.ACCESSIBILITY_ID, "Tap to login with given credentials")

    def login(self, username, password):
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).send_keys(password)
        self.find(self.LOGIN_BTN).click()