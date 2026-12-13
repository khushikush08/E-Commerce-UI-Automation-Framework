from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utilities.config import STANDARD_USER, PASSWORD

def logged_in_inventory(driver):
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    return InventoryPage(driver)

def test_inventory_has_products(driver):
    page = logged_in_inventory(driver)
    assert page.item_count() == 6

def test_inventory_names_are_not_empty(driver):
    page = logged_in_inventory(driver)
    assert all(name.strip() for name in page.item_names())

def test_sort_name_a_to_z(driver):
    page = logged_in_inventory(driver)
    page.sort("az")
    names = page.item_names()
    assert names == sorted(names)

def test_sort_name_z_to_a(driver):
    page = logged_in_inventory(driver)
    page.sort("za")
    names = page.item_names()
    assert names == sorted(names, reverse=True)

def test_sort_price_low_to_high(driver):
    page = logged_in_inventory(driver)
    page.sort("lohi")
    prices = page.item_prices()
    assert prices == sorted(prices)

def test_sort_price_high_to_low(driver):
    page = logged_in_inventory(driver)
    page.sort("hilo")
    prices = page.item_prices()
    assert prices == sorted(prices, reverse=True)
