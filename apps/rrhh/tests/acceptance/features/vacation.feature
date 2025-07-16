Feature: Calculate remaining vacation days

  Scenario: Remaining days are calculated based on approved and pending trips
    Given a VacationSummary with 21 total vacation days
    And approved and pending trips
    When I calculate the remaining vacation days
    Then the result should match the expected calculation logic