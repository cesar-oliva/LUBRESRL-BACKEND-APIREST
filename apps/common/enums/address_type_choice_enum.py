from django.db import models

class AddressTypeChoice(models.TextChoices):
    TAX = "fi", "Fiscal"
    COMMERCIAL = "co", "Comercial"
    WAREHOUSE = "de", "Depósito"

