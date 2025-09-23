from django.db import models

class TaxPayerTypeChoice(models.TextChoices):
    LOCAL_AGREEMENT = "cl", "Convenio Local"
    MULTILATERAL_AGREEMENT = "cm", "Convenio Multilateral"
    EXENT = "ex", "Exento"  

    

