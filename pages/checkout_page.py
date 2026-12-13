from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    POSTAL = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    def fill_customer(self, first, last, postal):
        self.find(self.FIRST).send_keys(first)
        self.find(self.LAST).send_keys(last)
        self.find(self.POSTAL).send_keys(postal)

    def continue_checkout(self):
        self.click(self.CONTINUE)

    def error_message(self):
        return self.text(self.ERROR)

    def finish(self):
        self.click(self.FINISH)

    def confirmation(self):
        return self.text(self.COMPLETE_HEADER)

    def total(self):
        return self.text(self.TOTAL)
