from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        self.find(locator).click()

    def send_keys(self, locator, value):
        self.find(locator).send_keys(value)

    def select_dropdown(self, locator, value):
        Select(self.find(locator)).select_by_visible_text(value)

    def get_text(self, locator):
        return self.find(locator).get_attribute("value")