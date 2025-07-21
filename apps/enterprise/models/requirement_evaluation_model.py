from django.db import models
from apps.abstract.models.requirement_base_model import AbstractRequirementEvaluation
from .requirement_model import Requirement



class RequirementEvaluation(AbstractRequirementEvaluation):

    class Meta:
        app_label = 'enterprise'
        verbose_name = "Requirement Evaluation"
        verbose_name_plural = "Requirement Evaluations"
        unique_together = ('requirement', )
    
    requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE, related_name='evaluations')

