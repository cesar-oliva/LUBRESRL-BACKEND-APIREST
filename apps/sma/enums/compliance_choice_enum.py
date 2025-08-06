from django.db import models


class ComplianceChoice(models.TextChoices):
    COMPLIANT = "CO", "CUMPLE"
    NON_COMPLIANT = "NC", "NO CUMPLE"
    NOT_APPLICABLE = "NA", "NO APLICABLE"
    IN_PROGRESS = "IP", "EN PROGRESO"
