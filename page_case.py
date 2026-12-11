from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



class CasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 20

        # Locators
        self.create_case_button = (By.XPATH, "//a[.//span[contains(text(),'Create A Case')]]")
        self.cardiology_option = (By.XPATH, "//ul[starts-with(@id, 'sub-menu--')]/li[2]/div")
        self.facilitynew_option = (By.XPATH, "//div[contains(@class, 'list-item-inner') and contains(text(), 'Faciliity new')]")
        self.skip_callback_device_button = (By.XPATH, "//div[contains(@class, 'list-item-inner') and contains(text(), 'Skip Callback Device')]")
        self.skip_patient_button = (By.XPATH, "//div[contains(@class, 'list-item-inner') and contains(text(), 'Skip Patient')]")
        self.create_and_view_case_button = (By.XPATH, "//div[contains(@class, 'list-item-inner') and contains(text(), 'Create') and contains(text(), 'View Case')]")
        self.case_details_heading = (By.ID, "patient-full-name")

    # ================= WAIT METHODS =================
    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_until_clickable(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_and_click(self, locator):
        self.wait_until_clickable(locator).click()

    # ================= ACTIONS =================
    def hover_create_case(self):
        element = self.wait_for_element(self.create_case_button)
        ActionChains(self.driver).move_to_element(element).perform()

    #def click_create_case(self):
        #element = WebDriverWait(self.driver, 20).until(
            #EC.element_to_be_clickable(self.create_case_button)
        #)
        #self.driver.execute_script("arguments[0].click();", element)

    def select_cardiology(self):
        self.wait_and_click(self.cardiology_option)

    def select_facilitynew(self):
       self.wait_and_click(self.facilitynew_option)

    def skip_call_back_device(self):
        self.wait_and_click(self.skip_callback_device_button)

    def skip_patient(self):
        self.wait_and_click(self.skip_patient_button)

    def create_and_view_case(self):
        self.wait_and_click(self.create_and_view_case_button)

    # ================= VALIDATION =================
    def is_case_details_loaded(self):
        return self.wait_for_element(self.case_details_heading).is_displayed()