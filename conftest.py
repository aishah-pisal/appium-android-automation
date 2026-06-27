import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

ROOT = os.path.dirname(os.path.abspath(__file__))
APK = os.path.join(ROOT, "mda-2.2.0-25.apk")

# device config is overridable so tests aren't pinned to one machine
DEVICE_NAME = os.getenv("DEVICE_NAME", "Android Device")
APPIUM_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723")

@pytest.fixture
def driver():
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.automation_name = "UiAutomator2"
    opts.device_name = DEVICE_NAME
    opts.app = APK
    opts.app_package = "com.saucelabs.mydemoapp.android"
    opts.app_activity = ".view.activities.SplashActivity"
    opts.no_reset = False

    drv = webdriver.Remote(APPIUM_URL, options=opts)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()