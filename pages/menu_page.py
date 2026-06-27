from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class MenuPage(BasePage):
    LOGIN_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")

    def tap_login(self):
        self.find(self.LOGIN_ITEM).click()