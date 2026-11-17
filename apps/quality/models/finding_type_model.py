from django.db import models


class FindingType(models.Model):
    class Code(models.TextChoices):
        NON_CONFORMITY = "non_conformity", "No conformidad"
        OBSERVATION = "observation", "Observación / desvío"
        IMPROVEMENT = "improvement", "Oportunidad de mejora"
        COMPLAINT = "complaint", "Reclamo"
        INCIDENT = "incident", "Acción derivada de accidente/incidente"

    code = models.CharField(max_length=30, choices=Code.choices, unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return self.name

