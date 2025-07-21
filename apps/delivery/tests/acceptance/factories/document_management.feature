Feature: Document lifecycle and renewals tracking

  As an SMA area manager or responsible person from any business unit
  I want to manage documents based on their issue date and validity period
  So that I can automatically track expiration dates and see the full renewal history with attached files

  Scenario: Expiration is calculated based on issue date and validity
  Given a document is created with issue date "2025-01-01" and validity of 180 days
  When I view the document details
  Then the expiration date should be "2025-06-30"

  Scenario: Add a new renewal with its own validity
  Given a document exists with issue date "2024-01-01" and validity of 365 days
  And the document has one renewal on "2025-01-01" with validity of 365 days
  When I view the document details
  Then the current expiration date should be "2026-01-01"

  Scenario: View list of all renewals for a document
  Given a document has the following renewals:
    | Renewal date | Validity days | File name        |
    | 2024-01-01   | 365           | renewal_2024.pdf |
    | 2025-01-01   | 365           | renewal_2025.pdf |
  When I view the document's renewal history
  Then I should see:
    | Renewal date | Expiration date | File name        |
    | 2025-01-01   | 2026-01-01      | renewal_2025.pdf |
    | 2024-01-01   | 2025-01-01      | renewal_2024.pdf |

Scenario: Filter expired and near-expiration documents
  Given today is "2025-07-01"
  And the system has these documents:
    | Name                     | Issue date | Validity days |
    | Driver License           | 2024-07-01 | 365           |
    | Tank Certification       | 2025-06-15 | 30            |
    | Hazardous Waste Permit   | 2024-06-01 | 400           |
  When I filter for documents expiring within the next 30 days
  Then I should see:
    | Name               | Expiration date |
    | Tank Certification | 2025-07-15      |

Scenario: Upload a file when renewing a document
  Given a document exists
  When I add a renewal with date "2025-01-01", validity of 365 days, and a file named "resolution_2025.pdf"
  Then the document should have one renewal with file "resolution_2025.pdf"