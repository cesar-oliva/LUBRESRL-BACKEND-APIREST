from django.db import models

class TaxPayerChoice(models.TextChoices):
    LOCAL_AGREEMENT = "cl", "Convenio Local"
    MULTILATERAL_AGREEMENT = "cm", "Convenio Multilateral"
    EXENT = "ex", "Exento"  

    

