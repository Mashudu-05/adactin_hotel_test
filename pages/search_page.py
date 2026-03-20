from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):

    LOCATION = (By.ID, "location")
    SEARCH_BTN = (By.ID, "Submit")

    FIRST_RESULT_LOCATION = (By.ID, "location_1")

    def select_location(self, location):
        self.select_dropdown(self.LOCATION, location)

    def click_search(self):
        self.click(self.SEARCH_BTN)

    def get_first_result_location(self):
        return self.get_text(self.FIRST_RESULT_LOCATION)