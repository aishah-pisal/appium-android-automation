from pages.main_page import MainPage
from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage
from pages.detail_page import DetailPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from pages.review_page import ReviewPage
from pages.confirmation_page import ConfirmationPage

USERNAME = "bob@example.com"
PASSWORD = "10203040"

def test_complete_purchase_flow(driver):
    # step 1: login
    main = MainPage(driver)
    main.open_menu()
    MenuPage(driver).tap_login()
    LoginPage(driver).login(USERNAME, PASSWORD)
    assert main.is_loaded()

    # step 2-3: open first product, verify, add to cart
    catalog = CatalogPage(driver)
    catalog.open_first_product()

    detail = DetailPage(driver)
    assert detail.get_title() == "Sauce Labs Backpack"
    detail.add_to_cart()

    # step 4a: open cart, verify item
    detail.open_cart()
    cart = CartPage(driver)
    assert cart.get_item_title() == "Sauce Labs Backpack"
    assert cart.get_item_quantity() == "1"

    # step 4b: proceed to checkout, enter shipping
    cart.proceed_to_checkout()
    checkout = CheckoutPage(driver)
    assert checkout.is_loaded()
    checkout.enter_shipping(
        name="Bob Test",
        address="123 Main St",
        city="Austin",
        zip_code="78701",
        country="USA",
    )

    # step 4c: enter payment
    payment = PaymentPage(driver)
    assert payment.is_loaded()
    payment.enter_payment(
        name="Bob Test",
        card="4111111111111111",
        expiry="03/26",
        cvv="123",
    )

    # step 4d: review order, place order
    review = ReviewPage(driver)
    assert review.is_loaded()
    review.place_order()

    # step 5: verify confirmation
    confirmation = ConfirmationPage(driver)
    assert confirmation.is_loaded()