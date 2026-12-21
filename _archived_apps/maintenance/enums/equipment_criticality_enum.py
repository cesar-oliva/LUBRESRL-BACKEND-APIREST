from django.db import models


class CriticalityChoice(models.TextChoices):
    HIGH = "HI", "ALTA"
    MEDIUM = "ME", "MEDIA"
    LOW = "LO", "BAJA"