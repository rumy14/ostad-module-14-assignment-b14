from pages.login_page import LoginPage

def test_locked_user(page):
    login = LoginPage(page)

    login.login("locked_out_user", "secret_sauce")

    assert "locked out" in login.get_error()
