from django.db import models

class DocumentTypeChoice(models.IntegerChoices):
    CUIT = 80, "CUIT"
    CUIL = 86, "CUIL"
    CDI = 87, "CDI"
    FOREIGN_TAX_ID = 83, "Identificación Tributaria Del Exterior"
    FOREIGN_DOCUMENT = 84, "Documento Del Exterior"
    FOREIGN_ID = 89, "LE"
    FOREIGN_CITIZEN_ID = 90, "LC"
    FOREIGN_ID_CARD = 91, "CI Extranjera"
    PASSPORT = 94, "Pasaporte"
    DNI = 96, "DNI"
    IN_PROCESS = 92, "En Trámite"
    BIRTH_CERTIFICATE = 93, "Acta De Nacimiento"
    OTHER = 99, "Otro"