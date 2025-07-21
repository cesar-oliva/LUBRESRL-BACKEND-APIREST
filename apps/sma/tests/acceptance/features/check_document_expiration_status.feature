# Como responsable del área de SMA
# Quiero poder consultar el estado de documentos con vencimiento
# Para visualizar el nombre del documento, unidad de negocio, fecha de última realización y la fecha de vencimiento


Feature: Check the expiration status of documents

  As an SMA area manager
  I want to view the status of any document with an expiration date
  So that I can see its name, business unit, last completion date, and expiration date

  Scenario: View all documents with expiration dates
    Given documents are registered with completion and expiration dates
    And each document is associated with a business unit
    When I check the expiration status of all documents
    Then I should see a list with:
      | Document name                            | Business unit     | Completion date      | Expiration date |
      | Informe DBO- DQO                         | AGRO              | 25/01/2025           | 25/07/2025           |
      | Informe fisicoquímico del agua           | AGRO              | 29/08/2024           | 29/08/2025           |
      | Informe bacteorológico del agua          | EESS              | 29/08/2024           | 29/08/2025           |
      | Informe bacteorológico del agua          | AGRO              | 29/08/2024           | 29/08/2025           |
      | Reinscripción Generador Residuos Peligrosos | AGRO           | 29/06/2025           | 29/06/2026           |
      | Reinscripción Generador Residuos Peligrosos | EESS           | 29/06/2025           | 29/06/2026           |  |