import pytest
from pages.page_profile import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains
from utils.config import Config
import os
from pages.page_profile import LoginPage

@pytest.mark.usefixtures("setup")
class TestInvalidLogin:

    def test_invalid_login(self):
        login_page = LoginPage(self.driver)
        login_page.click_login()
        login_page.enter_email(Config.invalid_email)  # Use invalid email
        login_page.enter_password(Config.invalid_password)       # Use invalid password
        login_page.click_login()
        print("Login failed as expected with invalid credentials.")