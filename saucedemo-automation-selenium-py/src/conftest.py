import pytest
import allure
import os
from datetime import datetime

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        # Take screenshot on failure
        try:
            driver = item.funcargs.get('driver', None) or item.funcargs.get('setup', None)
            if driver and hasattr(driver, 'get_screenshot_as_png'):
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"screenshot_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
        except:
            pass

def pytest_configure(config):
    # Create allure-results directory if it doesn't exist
    if not os.path.exists("allure-results"):
        os.makedirs("allure-results")
    
    # Configure Allure
    config.option.allure_report_dir = f"allure-results/{datetime.now().strftime('%Y%m%d_%H%M%S')}"