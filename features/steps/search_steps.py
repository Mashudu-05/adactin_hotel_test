from behave import given, when, then
from pages.search_page import SearchPage
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD

@given("user is logged in")
def step_logged_in(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open_url(BASE_URL)
    context.login_page.login(USERNAME, PASSWORD)

    context.search_page = SearchPage(context.driver)

@when('user selects location "{location}"')
def step_select_location(context, location):
    context.selected_location = location
    context.search_page.select_location(location)

@when("clicks search")
def step_click_search(context):
    context.search_page.click_search()

@then('results should show hotels in "{location}"')
def step_validate_results(context, location):
    actual_location = context.search_page.get_first_result_location()
    assert location == actual_location, f"Expected {location}, but got {actual_location}"