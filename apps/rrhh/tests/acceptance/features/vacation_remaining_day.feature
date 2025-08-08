Feature: Gestión de vacaciones: cálculo de días pendientes a salir
  Como responsable de Recursos Humanos  
  Quiero calcular cuántos días de vacaciones quedan disponibles por contrato
  Para planificar y gestionar adecuadamente las salidas de los empleados

  Scenario Outline: Los días restantes se calculan en base a viajes aprobados y requeridos 
    Given un VacationSummary con <total_dias> días totales de vacaciones  
    And viajes con los siguientes datos:  
      | start_date  | end_date    | state    |  
      | <start_1>   | <end_1>     | <state_1>|  
      | <start_2>   | <end_2>     | <state_2>|  
    When calculo los días restantes de vacaciones para el empleado  
    Then el resultado debería ser <dias_restantes>  

  Examples:  
    | total_dias | start_1    | end_1      | state_1 | start_2    | end_2      | state_2 | dias_restantes |  
    | 21         | 2025-07-01 | 2025-07-05 | A       | 2025-07-10 | 2025-07-12 | R       | 11             |  
    | 21         | 2025-07-01 | 2025-07-03 | A       | 2025-07-10 | 2025-07-10 | C       | 16.5           |  
    | 21         | 2025-07-01 | 2025-07-07 | A       | 2025-07-10 | 2025-07-15 | A       | 8              |