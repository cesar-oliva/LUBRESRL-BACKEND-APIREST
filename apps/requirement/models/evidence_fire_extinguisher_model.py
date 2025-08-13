from django.db import models
from apps.sma.models.fire_extinguisher_model import FireExtinguisher
from apps.requirement.abstracts.evidence_abstract import AbstractEvidence


class FireExtinguisherEvidence(AbstractEvidence):

    def __str__(self):
        return f"{self.extinguisher.serial_number} "

    class Meta:
        ordering = ["supply"]

    extinguisher = models.ForeignKey(
        FireExtinguisher,
        on_delete=models.CASCADE,
        related_name="fireextinguisher_evidence",
    )
    iso_code = models.CharField(
        verbose_name="iso", max_length=20, blank=True, null=True
    )
