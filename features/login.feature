Feature: Login functionality
  As a registered user
  I want to log into the Adactin Hotel App
  So that I can access the hotel search dashboard

  Scenario: Valid Login
    Given user launches the application
    When user logs in with valid credentials
    Then user should be logged in successfully