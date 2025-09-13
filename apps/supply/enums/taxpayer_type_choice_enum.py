from django.db import models

class TaxPayerTypeChoice(models.TextChoices):
    LOCAL_AGREEMENT = "CL", "Convenio Local"
    MULTILATERAL_AGREEMENT = "CM", "Convenio Multilateral"

