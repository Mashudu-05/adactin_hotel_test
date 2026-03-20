Feature: Hotel Search

  Scenario: Verify location results match selection
    Given user is logged in
    When user selects location "Sydney"
    And clicks search
    Then results should show hotels in "Sydney"