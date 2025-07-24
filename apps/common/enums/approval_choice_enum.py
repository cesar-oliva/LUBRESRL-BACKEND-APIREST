from django.db import models


class ApprovalChoice(models.TextChoices):
    APPROVED = "ap", "APROBADO"
    APPROVED_WITH_OBSERVATION = "ao", "APROBADO CON OBSERVACIONES"
    OBSERVED = "ob", "OBSERVADO"
    NOT_APPROVED = "na", "NO APROBADO"
