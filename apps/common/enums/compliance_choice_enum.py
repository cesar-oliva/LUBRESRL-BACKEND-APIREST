from django.db import models


class ComplianceChoice(models.TextChoices):
    COMPLIANT = "co", "CUMPLE"
    NON_COMPLIANT = "nc", "NO CUMPLE"
    NOT_APPLICABLE = "na", "NO APLICABLE"
    IN_PROGRESS = "ip", "EN PROGRESO"
