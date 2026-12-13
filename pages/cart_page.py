from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):

    ITEMS = (By.CLASS_NAME, "cart_item")
    CART_LIST = (By.CLASS_NAME, "cart_list")

    CONTINUE = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def wait_for_cart(self):
        self.wait.until(
            EC.presence_of_element_located(self.CART_LIST)
        )

    def item_count(self):
        self.wait_for_cart()

        return len(
            self.driver.find_elements(*self.ITEMS)
        )

    def wait_for_item_count(self, expected_count):
        self.wait_for_cart()

        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.ITEMS)
            ) == expected_count
        )

    def item_names(self):
        self.wait_for_item_count(1)

        return [
            element.find_element(
                By.CLASS_NAME, "inventory_item_name"
            ).text
            for element in self.driver.find_elements(*self.ITEMS)
        ]

    def remove_backpack(self):
        self.click((By.ID, "remove-sauce-labs-backpack"))

    def checkout(self):
        self.click(self.CHECKOUT)