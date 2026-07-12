import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException

ROOT = os.path.dirname(os.path.abspath(__file__))
APK = os.path.join(ROOT, "mda-2.2.0-25.apk")

PLATFORM_NAME = "Android"
AUTOMATION_NAME = "UiAutomator2"
DEVICE_NAME = os.getenv("DEVICE_NAME", "Android Device")
APPIUM_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.saucelabs.mydemoapp.android"
APP_ACTIVITY = ".view.activities.SplashActivity"

@pytest.fixture(scope="session")
def driver():
    opts = UiAutomator2Options()
    opts.platform_name = PLATFORM_NAME
    opts.automation_name = AUTOMATION_NAME
    opts.device_name = DEVICE_NAME
    opts.app = APK
    opts.app_package = APP_PACKAGE
    opts.app_activity = APP_ACTIVITY
    opts.no_reset = False

    # connects to the Appium server, starts the session
    drv = webdriver.Remote(APPIUM_URL, options=opts)
    drv.implicitly_wait(0)

    _dismiss_compat_dialog(drv)

    yield drv
    drv.quit()

@pytest.fixture(autouse=True)
def reset_app_state(driver):
    driver.terminate_app(APP_PACKAGE)
    driver.activate_app(APP_PACKAGE)

    _dismiss_compat_dialog(driver)

    yield

def _dismiss_compat_dialog(drv):
    try:
        drv.find_element(AppiumBy.XPATH, "//*[@text=\"Don't Show Again\"]").click()
    except NoSuchElementException:
        pass
