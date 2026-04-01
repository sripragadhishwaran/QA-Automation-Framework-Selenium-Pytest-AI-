from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_items = (By.CLASS_NAME, "inventory_item_name")

    def add_item(self):
        self.driver.find_element(*self.add_to_cart_btn).click()

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def get_cart_items(self):
        return self.driver.find_elements(*self.cart_items)