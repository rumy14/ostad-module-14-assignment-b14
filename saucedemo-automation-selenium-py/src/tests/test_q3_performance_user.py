import pytest
import allure
from src.utils.driver_manager import DriverManager
from src.pages.LoginPage import LoginPage
from src.pages.ProductsPage import ProductsPage
from src.pages.CartPage import CartPage
from src.pages.CheckoutPage import CheckoutPage
from src.utils.config import Config

@allure.feature("Q3 - Performance Glitch User Test")
@allure.story("Complete purchase journey with performance_glitch_user")
class TestPerformanceUser:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = DriverManager.get_driver()
        self.login_page = LoginPage(self.driver)
        yield
        self.driver.quit()
    
    @allure.title("Complete purchase journey with performance_glitch_user")
    @allure.severity(allure.severity_level.NORMAL)
    def test_performance_user_purchase_journey(self):
        # Login
        with allure.step("Login with performance_glitch_user"):
            self.login_page.login(Config.PERFORMANCE_USER, Config.PASSWORD)
            self.products_page = ProductsPage(self.driver)
            assert "Products" in self.products_page.get_text(ProductsPage.PRODUCTS_TITLE)
        
        # Reset App State
        with allure.step("Reset App State from hamburger menu"):
            self.products_page.reset_app_state()
        
        # Filter by name Z to A
        with allure.step("Filter products by name (Z to A)"):
            self.products_page.filter_by_name_z_to_a()
        
        # Get first product name
        with allure.step("Get first product name after filtering"):
            first_product_name = self.products_page.get_first_product_name()
            assert first_product_name != ""
            
            allure.attach(self.driver.get_screenshot_as_png(), 
                         name="filtered_products",
                         attachment_type=allure.attachment_type.PNG)
        
        # Add first product to cart
        with allure.step("Add first product to cart"):
            self.products_page.add_product_to_cart(0)
            cart_count = self.products_page.get_cart_count()
            assert cart_count == 1
        
        # Go to cart
        with allure.step("Navigate to cart"):
            self.products_page.go_to_cart()
            self.cart_page = CartPage(self.driver)
        
        # Go to checkout
        with allure.step("Navigate to checkout"):
            self.cart_page.go_to_checkout()
            self.checkout_page = CheckoutPage(self.driver)
        
        # Fill checkout info
        with allure.step("Fill checkout information"):
            self.checkout_page.fill_checkout_info()
        
        # Verify product name and total price
        with allure.step("Verify product name at checkout"):
            checkout_products = self.checkout_page.get_item_names_at_checkout()
            assert len(checkout_products) == 1
            assert checkout_products[0] == first_product_name
        
        with allure.step("Verify total price is displayed"):
            total_price = self.checkout_page.get_total_price()
            assert total_price > 0
            
            allure.attach(self.driver.get_screenshot_as_png(), 
                         name="performance_user_checkout",
                         attachment_type=allure.attachment_type.PNG)
        
        # Finish purchase
        with allure.step("Finish the purchase"):
            self.checkout_page.finish_purchase()
        
        # Verify success message
        with allure.step("Verify successful order message"):
            success_message = self.checkout_page.get_success_message()
            assert "Thank you for your order!" in success_message
        
        # Go back to products
        with allure.step("Go back to products page"):
            self.checkout_page.go_back_to_products()
        
        # Reset App State again
        with allure.step("Reset App State again"):
            self.products_page.reset_app_state()
            cart_count = self.products_page.get_cart_count()
            assert cart_count == 0
        
        # Logout
        with allure.step("Log out"):
            self.products_page.logout()
            assert self.login_page.is_displayed(LoginPage.LOGIN_BUTTON)