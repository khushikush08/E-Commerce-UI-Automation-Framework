from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    SORT = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    BACKPACK_ADD = (By.ID, "add-to-cart-sauce-labs-backpack")
    BIKE_LIGHT_ADD = (By.ID, "add-to-cart-sauce-labs-bike-light")

    def item_count(self):
        return len(self.elements(self.ITEMS))

    def item_names(self):
        return [
            e.find_element(By.CLASS_NAME, "inventory_item_name").text
            for e in self.elements(self.ITEMS)
        ]

    def item_prices(self):
        return [
            float(
                e.find_element(
                    By.CLASS_NAME, "inventory_item_price"
                ).text.replace("$", "")
            )
            for e in self.elements(self.ITEMS)
        ]

    def sort(self, value):
        Select(self.find(self.SORT)).select_by_value(value)

    def wait_for_badge(self, expected):
        if expected == "0":
            self.wait.until(
                EC.invisibility_of_element_located(self.CART_BADGE)
            )
        else:
            self.wait.until(
                EC.text_to_be_present_in_element(
                    self.CART_BADGE, expected
                )
            )

    def add_backpack(self):
        self.click(self.BACKPACK_ADD)
        self.wait_for_badge("1")

    def add_bike_light(self):
        self.click(self.BIKE_LIGHT_ADD)
        self.wait_for_badge("2")

    def cart_badge(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return badges[0].text if badges else "0"

    def open_cart(self):
        self.click(self.CART_LINK)

        self.wait.until(
            EC.url_contains("cart.html")
        )

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)