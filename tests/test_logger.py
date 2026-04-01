from utils.logger import get_logger
from utils.driver_factory import get_driver
from config.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
logger = get_logger()

def test_login():
    driver = get_driver()
    logger.info("Browser launched")

    driver.get(BASE_URL)
    logger.info("Website opened")

    login = LoginPage(driver)

    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_login()

    try:
        assert "inventory" in driver.current_url
        logger.info("Login successful")
    except:
        logger.error("Login failed")
        take_screenshot(driver, "login_failure")
        raise

    driver.quit()