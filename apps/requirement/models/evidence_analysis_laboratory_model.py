from django.db import models
from apps.requirement.abstracts.evidence_abstract import AbstractEvidence
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis


class LaboratoryAnalysisEvidence(AbstractEvidence):

    def __str__(self):
        return f" - "

    class Meta:
        ordering = ["supply"]

    laboratory_analysis = models.ForeignKey(
        LaboratoryAnalysis,
        on_delete=models.CASCADE,
        related_name="laboratory_evidence",
    )
    sampling_point = models.CharField(
        max_length=100, verbose_name="Punto de muestreo"
    )
    usage = models.CharField(max_length=50, verbose_name="Uso")
    water_supply_system = models.CharField(
        max_length=100, verbose_name="Sistema de Provisión de Agua"
    )
