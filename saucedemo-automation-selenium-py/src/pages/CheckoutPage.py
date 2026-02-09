from src.pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class CheckoutPage(BasePage):
    # Locators
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    
    # Checkout Overview Locators
    CHECKOUT_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    
    # Complete Page Locators
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    
    def fill_checkout_info(self, first_name="Test", last_name="User", postal_code="12345"):
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)
    
    def get_item_names_at_checkout(self):
        return [item.text for item in self.find_elements(self.ITEM_NAMES)]
    
    def get_total_price(self):
        total_text = self.get_text(self.TOTAL)
        # Extract numeric value from text like "Total: $65.98"
        import re
        match = re.search(r'\$(\d+\.\d+)', total_text)
        return float(match.group(1)) if match else 0.0
    
    def finish_purchase(self):
        self.click(self.FINISH_BUTTON)
    
    def get_success_message(self):
        return self.get_text(self.COMPLETE_HEADER)
    
    def go_back_to_products(self):
        self.click(self.BACK_HOME_BUTTON)