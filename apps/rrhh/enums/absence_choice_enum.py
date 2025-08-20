from django.db import models


class AbsenceChoice(models.TextChoices):
    PENDING = "PE", "PENDIENTE"
    APPROVED = "AP", "APROBADA"
    REJECTED = "RE", "RECHAZADA"
    CANCELLED = "CA", "CANCELADA"



