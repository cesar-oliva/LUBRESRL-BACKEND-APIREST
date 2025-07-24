from django.db import models


class JurisdictionChoice(models.TextChoices):
    NATIONAL = "na", "NACIONAL"
    PROVINCIAL = "pr", "PROVINCIAL"
    MUNICIPAL = "mu", "MUNICIPAL"
    INTERNATIONAL = "in", "INTERNACIONAL"
