Feature: Gestión de ausencias por enfermedad: registro de días otorgados justificados
  Como responsable de Recursos Humanos
  Quiero registrar cuántos días de ausencia por enfermedad justificada se toman en cada contrato
  Para planificar y gestionar adecuadamente los reemplazos de los empleados

  Scenario Outline: Registrar días de ausencia justificada según el certificado médico
    Given un contrato con estado activo <is_active>
    And que se presenta un certificado médico por <dias_certificado> días de ausencia
    When registro los días de ausencia por enfermedad
    Then el empleado debería tener <dias_registrados> días de ausencia justificada registradas

    Examples:
      | is_active | dias_certificado | dias_registrados |
      | true      | 5                | 5                |
      | true      | 10               | 10               |
      | true      | 15               | 15               |

  Scenario: No se registran ausencias si el contrato está inactivo
    Given que el contrato del empleado está activo: false
    And que se presenta un certificado médico por 7 días
    When se intenta registrar la ausencia por enfermedad
    Then el sistema no debe registrar ningún día de ausencia

  Scenario: No se registra ausencia justificada si el certificado es por 0 días
    Given que el contrato del empleado está activo: true
    And que se presenta un certificado médico por 0 días
    When se registra la ausencia por enfermedad de 1 día
    Then el sistema debe registrar 1 día de ausencia no justificada

  Scenario: No se registra ausencia justificada si no se presenta certificado médico
    Given que el contrato del empleado está activo: true
    And que no se presenta ningún certificado médico
    When se registra la ausencia por enfermedad de 10 días
    Then el sistema debe registrar 10 días de ausencia no justificada

  Scenario: Parte de la ausencia no está justificada según el certificado médico
    Given que el contrato del empleado está activo: true
    And que el empleado presenta un certificado médico por 5 días
    And que se ausentó por enfermedad durante 10 días
    When se registra la ausencia por enfermedad
    Then el sistema debe registrar 5 días de ausencia justificada y 5 días de ausencia no justificada