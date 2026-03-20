# pages/login_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class LoginPage(BasePage):

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login")
    DASHBOARD_MARKER = (By.XPATH, "//td[contains(text(),'Search Hotel')]")

    def login(self, username, password):
        self.send_keys(self.USERNAME, username)
        self.send_keys(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.DASHBOARD_MARKER))
            return True
        except Exception:
            return False