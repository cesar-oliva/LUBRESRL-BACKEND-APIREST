from django.db import models


class RiskChoice(models.TextChoices):
    UNSAFE_ACT = "ua", "ACTO INSEGURO"
    UNSAFE_CONDITION = "uc", "CONDICIÓN INSEGURA"
