from django.db import models

class DocumentTypeChoice(models.IntegerChoices):
    CUIT = 80, "CUIT"
    CUIL = 86, "CUIL"
    CDI = 87, "CDI"
    FOREIGN_TAX_ID = 83, "IDENT. TRIBUTARIA DEL EXTERIOR"
    FOREIGN_DOCUMENT = 84, "DOCUMENTO DEL EXTERIOR"
    CI_EXTRANGER = 91, "CI EXTRANGERA"
    PASSPORT = 94, "PASAPORTE" 
    DNI = 96, "DNI"
    OTHER = 99, "OTRO"
