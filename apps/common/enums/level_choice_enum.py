from django.db import models


class LevelChoice(models.TextChoices):
    LOW_LEVEL = "ll", "NIVEL BAJO"
    MEDIUM_LEVEL = "ml", "NIVEL MODERADO"
    HIGH_LEVEL = "hl", "NIVEL ALTO"
    CRITICAL_LEVEL = "cl", "NIVEL CRÍTICO"
    NOT_APPLICABLE = "na", "NO APLICABLE"
