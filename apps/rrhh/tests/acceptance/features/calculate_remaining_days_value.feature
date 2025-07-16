Feature: Realizar el calculo de los dias restantes de vacaciones

  Scenario: Los días restantes se calculan en base a viajes aprobados y pendientes
    Given un VacationSummary con 21 días totales de vacaciones
    And viajes aprobados y pendientes
    When calculo los días restantes de vacaciones
    Then el resultado debería coincidir con la lógica de cálculo esperada
  
  Scenario Outline: Los días restantes se calculan en base a viajes aprobados y pendientes
    Given un VacationSummary con <total_dias> días totales de vacaciones
    And viajes aprobados y pendientes con los siguientes viajes:
      | start_date  | end_date    | state   |
      | <start_1>   | <end_1>     | <state_1>|
      | <start_2>   | <end_2>     | <state_2>|
      
    When calculo los días restantes de vacaciones para cada uno
    Then el resultado debería ser <dias_restantes>

  Examples:
    | total_dias | start_1    | end_1      | state_1 | start_2    | end_2      | state_2 | dias_restantes |
    | 21         | 2025-07-01 | 2025-07-05 | A      | 2025-07-10 | 2025-07-12 | R       | 13             |
    | 21         | 2025-07-01 | 2025-07-03 | A      | 2025-07-10 |2025-07-10  | C       | 18             |
    | 21         | 2025-07-01 | 2025-07-07 | A      | 2025-07-10 | 2025-07-15 | A       | 9              |