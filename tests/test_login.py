import pytest
import json
from utils.driver_factory import get_driver
from pages.login_page import LoginPage
from config.config import BASE_URL

def load_data():
    with open("data/login_data.json") as f:
        return json.load(f)

@pytest.mark.parametrize("user", load_data())
def test_login_data(user):
    driver = get_driver()
    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.enter_username(user["username"])
    login.enter_password(user["password"])
    login.click_login()

    driver.quit()