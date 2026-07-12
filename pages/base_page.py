from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

class BasePage:
    """Base class for all page objects; provides a shared explicit-wait helper."""

    def __init__(self, driver):
        self.driver = driver

    def find(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def get_text(self, locator, timeout=10):
        # Screen-transition animations can invalidate an element between locating it and reading .text, 
        # so re-find on each retry instead of reusing a single element reference.
        return WebDriverWait(
            self.driver, timeout, ignored_exceptions=(StaleElementReferenceException,)
        ).until(lambda d: d.find_element(*locator).text)