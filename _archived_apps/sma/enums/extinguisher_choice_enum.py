from django.db import models


class FireExtinguisherChoice(models.TextChoices):
    TO_UPDATE = "TU", "ACTUALIZAR"
    VALID = "VA", "VALIDO"
    EXPIRED = "EX", "VENCIDO"
    OUT_OF_SERVICE = "OS", "FUERA DE SERVICIO"
