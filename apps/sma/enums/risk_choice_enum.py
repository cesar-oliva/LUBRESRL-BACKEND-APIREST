from django.db import models


class RiskChoice(models.TextChoices):
    UNSAFE_ACT = "UA", "ACTO INSEGURO"
    UNSAFE_CONDITION = "UC", "CONDICIÓN INSEGURA"
