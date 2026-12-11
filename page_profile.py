from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time


class LoginPage:
    def __init__(self, driver):
        self.driver = driver  # type: ignore
        self.email_input = (By.ID, "email")  # type: ignore
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "loginBtn")
        self.timeout = 20  # Configurable timeout for waits
        self.profile_hover_button = (By.ID, "userMenuComponent")
        self.dropdown_option_button = (
            By.CSS_SELECTOR, "a[automation='subMenuItemStatusContent']"
        )
        self.photo_button = (By.ID, "profilePhotoTab")
        self.upload_button = (By.ID, "upload")  # Input element for file upload
        self.save_button = (By.CSS_SELECTOR, "button[ng-click='$ctrl.save()']")
        self.success_message = (By.XPATH, "//*[contains(text(), 'Profile updated successfully')]")

    def wait_for_element(self, locator):
        """Utility to wait for an element to be visible."""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def enter_email(self, email):
        """Enter email into the email input field."""
        self.wait_for_element(self.email_input).send_keys(email)

    def enter_password(self, password):
        """Enter password into the password input field."""
        self.wait_for_element(self.password_input).send_keys(password)

    def click_login(self):
        """Click the login button."""
        self.wait_for_element(self.login_button).click()

    def click_profile(self):
        """Click on the profile menu to hover over it."""
        self.wait_for_element(self.profile_hover_button).click()

    def click_profile_account(self):
        """Click on the profile account option from the dropdown."""
        self.wait_for_element(self.dropdown_option_button).click()

    def click_photo_tab(self):
        """Click on the photo tab."""
        self.wait_for_element(self.photo_button).click() 

    def upload_profile_picture(self, file_path):
        """Upload a profile picture by sending the file path."""
        WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(self.upload_button)  # Using the correct locator
        )
        file_input = WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
        )
        # Send the file path to the file input element
        file_input.send_keys(file_path)

    def save_profile(self):
        """Click the save button to confirm the upload."""
        WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(self.save_button)
        ).click()