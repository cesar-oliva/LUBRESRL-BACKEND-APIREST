from django.db import models

class StreetTypeChoice(models.TextChoices):
    AVENUE = "av", "Avenida"
    STREET= "cl", "Calle"
    PASSAGE = "ps", "Pasaje"
    ROUTE = "rt", "Ruta"
    BOULEVARD = "bl", "Boulevard"
    ROAD = "cm", "Camino"
    NEIGHBORHOOD = "ba", "Barrio"
    OTHER = "ot", "Otro"

