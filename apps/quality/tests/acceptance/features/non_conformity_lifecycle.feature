Feature: Gestión de no conformidades y hallazgos
  Como responsable del SGC
  Quiero conservar el historial del tratamiento
  Para asegurar la trazabilidad y cerrar solo acciones eficaces

  Scenario: Una reclasificación de reclamo agrega una no conformidad
    Given un hallazgo de calidad clasificado como reclamo y observación
    When el reclamo implica un incumplimiento formal
    Then el hallazgo también queda clasificado como no conformidad

  Scenario: Una reprogramación conserva el plazo original
    Given una acción correctiva con vencimiento original en "2030-06-30"
    When reprogramo la acción al "2030-07-15" con justificación "dependencia externa"
    Then el plazo original continúa siendo "2030-06-30"
    And existe un registro histórico de la reprogramación

