import pytest
import allure
from src.utils.driver_manager import DriverManager
from src.pages.LoginPage import LoginPage
from src.utils.config import Config

@allure.feature("Q1 - Locked User Test")
@allure.story("Login with locked_out_user and verify error message")
class TestLockedUser:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = DriverManager.get_driver()
        self.login_page = LoginPage(self.driver)
        yield
        self.driver.quit()
    
    @allure.title("Test locked_out_user login error")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_user_login(self):
        with allure.step("Login with locked_out_user"):
            self.login_page.login(Config.LOCKED_USER, Config.PASSWORD)
        
        with allure.step("Verify error message is displayed"):
            assert self.login_page.is_error_displayed(), "Error message not displayed"
        
        with allure.step("Verify correct error message"):
            error_message = self.login_page.get_error_message()
            expected_message = "Epic sadface: Sorry, this user has been locked out."
            assert expected_message in error_message, f"Expected '{expected_message}' but got '{error_message}'"
            
            allure.attach(self.driver.get_screenshot_as_png(), 
                         name="locked_user_error",
                         attachment_type=allure.attachment_type.PNG)