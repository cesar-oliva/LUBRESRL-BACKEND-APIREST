from django.db import models

class CityCategoryChoice(models.TextChoices):
    DEPARTMENT = "DP", "DEPARTAMENTO"
    PARTIDO = "PT", "PARTIDO"
