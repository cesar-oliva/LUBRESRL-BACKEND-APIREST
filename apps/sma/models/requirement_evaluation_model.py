from django.db import models
from django.utils import timezone
from apps.abstract.models.audit_model import Audit
from .requirement_model import Requirement
from .process_area_model import ProcessArea



class ComplianceStatus(models.TextChoices):
    COMPLIANT = 'compliant', 'Compliant'
    NON_COMPLIANT = 'non_compliant', 'Non Compliant'
    NOT_APPLICABLE = 'not_applicable', 'Not Applicable'
    IN_PROGRESS = 'in_progress', 'In Progress'

class RequirementEvaluation(Audit):

    class Meta:
        app_label = 'sma'
        verbose_name = "Requirement Evaluation"
        verbose_name_plural = "Requirement Evaluations"
        unique_together = ('requirement', 'process_area')

    def __str__(self):
        return f"{self.requirement} - {self.process_area} : {self.get_status_display()}"
    
    requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE, related_name='evaluations')
    process_area = models.ForeignKey(ProcessArea, on_delete=models.CASCADE, related_name='evaluations')
    status = models.CharField(
        max_length=20,
        choices=ComplianceStatus.choices,
        default=ComplianceStatus.IN_PROGRESS
    )
    evidence = models.TextField(blank=True)  
    observations = models.TextField(blank=True)
    evaluation_date = models.DateField(default=timezone.now)
    evaluator = models.CharField(max_length=255, blank=True)  