import pytest
from pages.page_profile import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains
from utils.config import Config
import os
from pages.page_profile import LoginPage

@pytest.mark.usefixtures("setup")
class TestLogin:
    def test_valid_login(self):
        login_page = LoginPage(self.driver)
        login_page.click_login()
        login_page.enter_email(Config.email)
        login_page.enter_password(Config.password)
        login_page.click_login()
    
        # Step 2: Hover over the profile button and click profile account
        actions = ActionChains(self.driver)
        profile_hover = login_page.wait_for_element(login_page.profile_hover_button)
        actions.move_to_element(profile_hover).perform()  # Hover over the profile menu
        print("Hovered over the profile menu successfully.")

        # Click dropdown option
        login_page.click_profile_account()
        print("Clicked on the profile account option.")

        # Step 3: Click on the Photo Tab
        login_page.click_photo_tab()
        print("Navigated to the Photo Tab.")

        # Path to the file to be uploaded
        file_path = os.path.abspath(Config.file_path)

        # Initialize ProfilePage
        login_page = LoginPage(self.driver)

        # Upload the profile picture
        login_page.upload_profile_picture(file_path)
        login_page.save_profile()