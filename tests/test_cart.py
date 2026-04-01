from utils.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from config.config import BASE_URL, USERNAME, PASSWORD
from utils.driver_factory import get_driver

def test_add_to_cart():
    driver = get_driver()
    driver.get(BASE_URL)

    login = LoginPage(driver)
    cart = CartPage(driver)

    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_login()

    cart.add_item()
    cart.open_cart()

    assert len(cart.get_cart_items()) > 0

    driver.quit()