from django.db import models


class StatusChoice(models.TextChoices):
    ACTIVE = "AC", "ACTIVO"
    INACTIVE = "IN", "INACTIVO"