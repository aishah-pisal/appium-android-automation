from pages.main_page import MainPage
from pages.menu_page import MenuPage
from pages.login_page import LoginPage

USERNAME = "bob@example.com"
PASSWORD = "10203040"

def test_login(driver):
    main = MainPage(driver)
    main.open_menu()

    menu = MenuPage(driver)
    menu.tap_login()

    login = LoginPage(driver)
    login.login(USERNAME, PASSWORD)

    assert main.is_loaded()   # catalog (Products title) visible after login