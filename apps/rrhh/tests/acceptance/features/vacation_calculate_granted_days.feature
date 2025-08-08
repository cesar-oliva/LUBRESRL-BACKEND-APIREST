 Feature: Gestión de vacaciones: cálculo de días otorgados
   Como responsable de Recursos Humanos  
   Quiero calcular cuántos días de vacaciones se otorgan a cada contrato
   Para planificar y gestionar adecuadamente las salidas de los empleados

    Scenario Outline: Los días otorgados de vacaciones se calculan en función de la antigüedad del contrato  
     Given un contrato con fecha de inicio dada <fecha_inicio>
     And el contrato está activo <is_active>
     When calculo los días otorgados por vacaciones  
     Then el empleado debería tener <dias_otorgados> días de vacaciones otorgados
    
    Examples:
      | fecha_inicio | is_active | dias_otorgados |
      | 2020-01-01   | True      | 14             |
      | 2024-01-01   | True      | 14             |
      | 2014-04-01   | True      | 28             |

#   Scenario: Un contrato no activo no otorga días de vacaciones  
#     Given un contrato con fecha de inicio el 2020-01-01  
#     And el contrato está inactivo  
#     When calculo los días otorgados por vacaciones  
#     Then el empleado debería tener 0 días de vacaciones otorgados

#   Scenario: Un contrato con menos de 6 meses de antigüedad asigna 1 día por cada 20 días hábiles  
#     Given un contrato con fecha de inicio el 2025-06-01  
#     And el contrato está activo  
#     And hoy es 2025-08-01  
#     When calculo los días otorgados por vacaciones  
#     Then el empleado debería tener 3 días de vacaciones otorgados

  