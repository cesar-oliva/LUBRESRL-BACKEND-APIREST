import factory
from factory.django import DjangoModelFactory
from datetime import date
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis


class LaboratoryAnalysisFactory(DjangoModelFactory):
    
    class Meta:
        model = LaboratoryAnalysis

    description = factory.Sequence(lambda n: f"Análisis #{n + 1}")
    