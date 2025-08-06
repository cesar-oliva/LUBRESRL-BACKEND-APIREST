from django.db import models


class AuditChoice(models.TextChoices):
    INTERNAL_AUDIT = "IA", "AUDITORIA INTERNA"
    EXTERNAL_AUDIT = "EA", "AUDITORIA EXTERNA"
