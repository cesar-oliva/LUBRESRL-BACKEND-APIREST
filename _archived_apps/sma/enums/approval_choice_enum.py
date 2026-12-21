from django.db import models


class ApprovalChoice(models.TextChoices):
    APPROVED = "AP", "APROBADO"
    APPROVED_WITH_OBSERVATION = "AO", "APROBADO CON OBSERVACIONES"
    OBSERVED = "OB", "OBSERVADO"
    NOT_APPROVED = "NA", "NO APROBADO"
