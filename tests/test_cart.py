from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from utilities.config import STANDARD_USER, PASSWORD


def open_inventory(driver):

    LoginPage(driver).open().login(
        STANDARD_USER, PASSWORD
    )

    return InventoryPage(driver)


def test_add_one_product_and_verify_badge(driver):

    inventory = open_inventory(driver)

    inventory.add_backpack()

    assert inventory.cart_badge() == "1"


def test_add_two_products_and_verify_badge(driver):

    inventory = open_inventory(driver)

    inventory.add_backpack()
    inventory.add_bike_light()

    assert inventory.cart_badge() == "2"


def test_cart_contains_added_product(driver):

    inventory = open_inventory(driver)

    inventory.add_backpack()
    inventory.open_cart()

    cart = CartPage(driver)

    cart.wait_for_item_count(1)

    assert cart.item_count() == 1

    assert "Sauce Labs Backpack" in cart.item_names()


def test_remove_product_from_cart(driver):

    inventory = open_inventory(driver)

    inventory.add_backpack()
    inventory.open_cart()

    cart = CartPage(driver)

    cart.wait_for_item_count(1)

    assert cart.item_count() == 1

    cart.remove_backpack()

    cart.wait_for_item_count(0)

    assert cart.item_count() == 0


def test_empty_cart_has_no_items(driver):

    inventory = open_inventory(driver)

    inventory.open_cart()

    cart = CartPage(driver)

    assert cart.item_count() == 0