from django.db import models


class LevelChoice(models.TextChoices):
    LOW_LEVEL = "LL", "NIVEL BAJO"
    MEDIUM_LEVEL = "ML", "NIVEL MODERADO"
    HIGH_LEVEL = "HL", "NIVEL ALTO"
    CRITICAL_LEVEL = "CL", "NIVEL CRÍTICO"
    NOT_APPLICABLE = "NA", "NO APLICABLE"
