from django.db import models


class JurisdictionChoice(models.TextChoices):
    NATIONAL = "NA", "NACIONAL"
    PROVINCIAL = "PR", "PROVINCIAL"
    MUNICIPAL = "MU", "MUNICIPAL"
    INTERNATIONAL = "IN", "INTERNACIONAL"
