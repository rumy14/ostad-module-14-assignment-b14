from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_standard_user_checkout(page):
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.login("standard_user", "secret_sauce")

    inventory.reset_app_state()

    inventory.add_backpack()
    inventory.add_bike_light()
    inventory.add_tshirt()

    inventory.go_to_cart()

    page.click("#checkout")
    page.fill("#first-name", "Test")
    page.fill("#last-name", "User")
    page.fill("#postal-code", "1207")
    page.click("#continue")

    assert page.locator(".summary_info").is_visible()

    page.click("#finish")

    assert "THANK YOU FOR YOUR ORDER" in page.locator(".complete-header").text_content()
