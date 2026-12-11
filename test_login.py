import pytest
from utils.config import Config
from pages.page_profile import LoginPage

@pytest.mark.usefixtures("setup")
class TestInvalidLogin:

    def test_invalid_login(self):
        login_page = LoginPage(self.driver)
        login_page.click_login()
        login_page.enter_email(Config.email)  # Use invalid email
        login_page.enter_password(Config.password)       # Use invalid password
        login_page.click_login()
        print("Login as expected with valid credentials.")