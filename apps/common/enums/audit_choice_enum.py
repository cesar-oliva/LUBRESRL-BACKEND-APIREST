from django.db import models


class AuditChoice(models.TextChoices):
    INTERNAL_AUDIT = "ia", "AUDITORIA INTERNA"
    EXTERNAL_AUDIT = "ea", "AUDITORIA EXTERNA"
