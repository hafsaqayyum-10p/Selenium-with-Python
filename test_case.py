import pytest
from pages.page_case import CasePage
from pages.page_profile import LoginPage
from utils.config import Config

@pytest.mark.usefixtures("setup")
class TestCase:

    def test_create_case(self):
        # Initialize page objects with the shared driver from setup
        login_page = LoginPage(self.driver)
        case_page = CasePage(self.driver)

        # Login steps
        login_page.click_login()
        login_page.enter_email(Config.email)
        login_page.enter_password(Config.password)
        login_page.click_login()

        # Case creation steps
        case_page.hover_create_case()
        print("[Step] Clicked 'Create a Case'")

        case_page.select_cardiology()
        print("[Step] Selected 'Cardiology'")

        case_page.select_facilitynew()
        print("[Step] Selected 'Facility new'")

        case_page.skip_call_back_device()
        print("[Step] Skipped 'Call Back Device'")

        case_page.skip_patient()
        print("[Step] Skipped 'Patient'")

        case_page.skip_intake_and_view_case()
        print("[Step] Skip Intake and View Case'")

        case_page.create_and_view_case()
        print("[Step] Created and viewed case")

        # Assertion
        assert case_page.is_case_details_loaded(), "❌ Case details page did not load"
        print("✅ Case creation flow passed and case details are visible.")
