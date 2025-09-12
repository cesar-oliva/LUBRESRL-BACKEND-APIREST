from django.db import models

class TaxPayerTypeChoice(models.CharFieldrChoices):
    LOCAL_AGREEMENT = "CL", "Convenio Local"
    MULTILATERAL_AGREEMENT = "CM", "Convenio Multilateral"

