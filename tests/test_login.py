import pytest
from pages.login_page import LoginPage
from utilities.config import STANDARD_USER, PASSWORD, LOCKED_USER

def test_login_page_title(driver):
    page = LoginPage(driver).open()
    assert driver.title == "Swag Labs"

def test_valid_login(driver):
    page = LoginPage(driver).open()
    page.login(STANDARD_USER, PASSWORD)
    assert "inventory.html" in driver.current_url

@pytest.mark.parametrize("username,password,expected", [
    ("wrong_user", "wrong_password", "Username and password do not match"),
    (STANDARD_USER, "wrong_password", "Username and password do not match"),
    ("", "", "Username is required"),
    (STANDARD_USER, "", "Password is required"),
])
def test_invalid_login_messages(driver, username, password, expected):
    page = LoginPage(driver).open()
    page.login(username, password)
    assert expected in page.error_message()

def test_locked_out_user(driver):
    page = LoginPage(driver).open()
    page.login(LOCKED_USER, PASSWORD)
    assert "locked out" in page.error_message().lower()

def test_logout(driver):
    from pages.inventory_page import InventoryPage
    page = LoginPage(driver).open()
    page.login(STANDARD_USER, PASSWORD)
    InventoryPage(driver).logout()
    assert driver.current_url.rstrip("/") == page.URL.rstrip("/")
