Feature: Crear un análisis de laboratorio

  Como usuario del sistema de sma
  Quiero registrar nuevos análisis con su unidad de negocio y departamento
  Para poder llevar un control organizado y centralizado de los estudios disponibles

  Scenario Outline: El usuario crea un análisis con unidad de negocio y departamento
    Given que existe una unidad de negocio llamada "<unidad_negocio>"
    And un departamento llamado "<departamento>"
    When el usuario crea un nuevo análisis de laboratorio con la descripción "<analisis>"
    Then el sistema debe tener registrado "<cantidad>" análisis

  Examples:
  | unidad_negocio | departamento   | analisis          | cantidad |
  | agro           | administracion | bacteorologico    |   1      |
  | eess           | ventas full    | fisico quimico    |   2      |
  | agro           | sma            | efluentes         |   3      |