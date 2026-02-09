from src.pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class CartPage(BasePage):
    # Locators
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    
    def get_cart_items(self):
        return self.find_elements(self.CART_ITEMS)
    
    def get_item_names(self):
        return [item.text for item in self.find_elements(self.ITEM_NAMES)]
    
    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)