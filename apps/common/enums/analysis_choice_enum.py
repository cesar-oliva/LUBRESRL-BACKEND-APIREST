from django.db import models


class AnalysisChoice(models.TextChoices):
    TO_UPDATE = "tu", "ACTUALIZAR"
    VALID = "va", "VALIDO"
    EXPIRED = "ex", "EXPIRADO"
    OUT_OF_SERVICE = "os", "FUERA DE SERVICIO"
