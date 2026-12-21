from django.db import models


class AnalysisChoice(models.TextChoices):
    TO_UPDATE = "TU", "ACTUALIZAR"
    VALID = "VA", "VALIDO"
    EXPIRED = "EX", "EXPIRADO"
    OUT_OF_SERVICE = "OS", "FUERA DE SERVICIO"
