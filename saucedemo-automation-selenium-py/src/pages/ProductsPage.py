from src.pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class ProductsPage(BasePage):
    # Locators
    HAMBURGER_MENU = (By.ID, "react-burger-menu-btn")
    RESET_APP_STATE = (By.ID, "reset_sidebar_link")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    SHOPPING_CART = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCTS_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[contains(text(), 'Add to cart')]")
    REMOVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Remove')]")
    FILTER_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    
    def open_menu(self):
        self.click(self.HAMBURGER_MENU)
    
    def reset_app_state(self):
        self.open_menu()
        self.click(self.RESET_APP_STATE)
        self.driver.refresh()
    
    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)
    
    def get_cart_count(self):
        try:
            return int(self.get_text(self.CART_BADGE))
        except:
            return 0
    
    def add_product_to_cart(self, product_index=0):
        add_buttons = self.find_elements(self.ADD_TO_CART_BUTTON)
        if product_index < len(add_buttons):
            add_buttons[product_index].click()
            return True
        return False
    
    def add_multiple_products(self, count=3):
        added_products = []
        add_buttons = self.find_elements(self.ADD_TO_CART_BUTTON)
        
        for i in range(min(count, len(add_buttons))):
            product_name = self.find_elements(self.PRODUCT_NAMES)[i].text
            add_buttons[i].click()
            added_products.append(product_name)
        
        return added_products
    
    def filter_by_name_z_to_a(self):
        filter_dropdown = self.find_element(self.FILTER_DROPDOWN)
        select = Select(filter_dropdown)
        select.select_by_value("za")
    
    def get_first_product_name(self):
        product_names = self.find_elements(self.PRODUCT_NAMES)
        return product_names[0].text if product_names else ""
    
    def go_to_cart(self):
        self.click(self.SHOPPING_CART)