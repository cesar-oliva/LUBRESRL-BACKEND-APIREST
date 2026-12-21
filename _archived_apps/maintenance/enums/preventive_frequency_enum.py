from django.db import models

class FrequencyChoice(models.TextChoices):
    DAILY = "DA", "DIARIO"
    WEEKLY = "WE", "SEMANAL"
    MONTHLY = "MO", "MENSUAL"
    QUARTERLY = "QU", "TRIMESTRAL"
    ANNUALLY = "AN", "ANUAL"
