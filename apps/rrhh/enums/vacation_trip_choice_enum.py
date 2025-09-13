from django.db import models


class VacationTripChoice(models.TextChoices):
    ASIGNED = "as", "ASIGNADA"
    REQUESTED = "pe", "SOLICITADA"
    APPROVED = "ap", "APROBADA"
    REJECTED = "re", "RECHAZADA"
    CANCELLED = "ca", "CANCELADA"



