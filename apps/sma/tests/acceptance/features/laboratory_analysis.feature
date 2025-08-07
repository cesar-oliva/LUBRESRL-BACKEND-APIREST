Feature: Creación y representación de análisis de laboratorio

  Como usuario del sistema
  Quiero poder crear análisis de laboratorio con una descripción única
  Para registrar distintos tipos de estudios a realizar

  Scenario Outline: Crear un análisis de laboratorio válido
    Given el sistema está preparado para registrar análisis de laboratorio
    When intento crear un análisis con descripción "<descripcion>"
    Then el análisis se guarda correctamente
    And su representación como string es "<descripcion>"

    Examples:
      | descripcion       |
      | bacteorologico    |
      | fisicoquimico     |
      | microbiológico    |

  Scenario Outline: No se permite duplicar descripciones
    Given ya existe un análisis con descripción "<descripcion>"
    When intento crear otro análisis con la misma descripción "<descripcion>"
    Then se lanza un error por descripción duplicada

    Examples:
      | descripcion     |
      | bacteorologico  |