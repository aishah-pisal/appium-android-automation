# Android Mobile UI Automation — [SauceLabs My Demo App](https://github.com/saucelabs/my-demo-app-android.git)

End-to-end UI test automation for the SauceLabs My Demo App, built with Appium,
Python, and pytest using the Page Object Model.

The suite covers one complete purchase journey:

1. Log in with valid credentials
2. Navigate to the product catalog
3. Add the first product to the cart
4. Complete checkout (shipping, payment, place order)
5. Verify the order confirmation screen

---

## Prerequisites

- **Java JDK 17+** (`JAVA_HOME` set)
- **Android SDK** with `adb` on `PATH` (`ANDROID_HOME` set)
- **Node.js** (LTS)
- **Appium 2.x+**: `npm install -g appium`
- **UiAutomator2 driver**: `appium driver install uiautomator2`
- **Python 3.9+**
- **One** Android device or emulator connected (check with `adb devices`)

The app under test (`mda-2.2.0-25.apk`) ships with the repo and installs
automatically — no manual install needed.

---

## Running

Start the Appium server and connect a device:

```bash
appium                 # leave running in its own terminal
adb devices            # confirm one device is connected
```

Then run everything with a single command:

```bash
./run.sh
```

`run.sh` creates a virtual environment, installs dependencies, and runs the suite.

Device name and server URL can be overridden without editing code:

```bash
DEVICE_NAME="Pixel_7" APPIUM_URL="http://127.0.0.1:4723" ./run.sh
```

---

## Structure

```
.
├── conftest.py            # driver fixture (setup / teardown)
├── pages/                 # Page Object Model — one class per screen
│   ├── base_page.py       #   shared driver + explicit-wait helper
│   ├── main_page.py
│   ├── menu_page.py
│   ├── login_page.py
│   ├── catalog_page.py
│   ├── detail_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── payment_page.py
│   ├── review_page.py
│   └── confirmation_page.py
├── tests/
│   ├── test_login.py
│   └── test_purchase.py   # full end-to-end flow
├── mda-2.2.0-25.apk
├── requirements.txt
├── run.sh
└── README.md
```

---

## Design notes

**Page Object Model.** Each screen has its own class in `pages/`. The locators
(how to find buttons and fields) live inside these classes, and each class has
methods like `login()` or `add_to_cart()`. The tests just call these methods, so
they read like a list of user steps. If a locator changes, I only fix it in one
place instead of every test.

**Choosing locators.** I tried to use accessibility id first, then resource-id,
because these stay the same even if the screen layout moves around. I avoided XPath
since it tends to break easily.

- Some buttons on different screens share the same resource-id (like the payment
  and place-order buttons), so for those I used the accessibility id instead, which
  is unique.
- All products in the catalog share the same resource-id, so I pick the first one
  by its position in the list. Because position can change, the test then checks
  the product title on the next screen to make sure it tapped the right product.

**Waits.** I don't use `time.sleep()` (fixed pauses). Instead every element lookup
waits up to 10 seconds for the element to appear, in the `find()` method in
`base_page.py`. This handles screens that take a moment to load, like the splash
screen at startup.

**Fresh start each test.** The setup reinstalls the app before each test, so every
test begins from a clean, logged-out state and the tests don't affect each other.
The downside is it's a little slower.

**Configuration.** The device name and server address can be set with environment
variables, so the tests aren't locked to my specific phone. The app package and
login details are kept in one place so they're easy to update.
