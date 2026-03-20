# steps/login_steps.py
from behave import given, when, then
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD

@given("user launches the application")
def step_launch(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open_url(BASE_URL)

@when("user logs in with valid credentials")
def step_login(context):
    context.login_page.login(USERNAME, PASSWORD)

@then("user should be logged in successfully")
def step_verify(context):
    assert context.login_page.is_logged_in(), "Login failed!"
    