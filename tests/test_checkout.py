from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utilities.config import STANDARD_USER, PASSWORD

def start_checkout(driver):
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)

def test_checkout_requires_first_name(driver):
    page = start_checkout(driver)
    page.find(page.LAST).send_keys("Tester")
    page.find(page.POSTAL).send_keys("248001")
    page.continue_checkout()
    assert "First Name is required" in page.error_message()

def test_checkout_requires_last_name(driver):
    page = start_checkout(driver)
    page.find(page.FIRST).send_keys("Khushi")
    page.find(page.POSTAL).send_keys("248001")
    page.continue_checkout()
    assert "Last Name is required" in page.error_message()

def test_checkout_requires_postal_code(driver):
    page = start_checkout(driver)
    page.find(page.FIRST).send_keys("Khushi")
    page.find(page.LAST).send_keys("Tester")
    page.continue_checkout()
    assert "Postal Code is required" in page.error_message()

def test_complete_purchase(driver):
    page = start_checkout(driver)
    page.fill_customer("Khushi", "Tester", "248001")
    page.continue_checkout()
    assert "checkout-step-two.html" in driver.current_url
    assert "$" in page.total()
    page.finish()
    assert "Thank you for your order!" in page.confirmation()
