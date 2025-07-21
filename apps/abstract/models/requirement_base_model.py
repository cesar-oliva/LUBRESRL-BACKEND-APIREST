from django.utils import timezone
from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit


class AbstractRequirementCategory(AbstractAudit):
    
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'requirement category'
        verbose_name_plural = 'requirement categories'

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)


class AbstractRequirementSource(AbstractAudit):
    
    class Meta:
        abstract = True
        app_label = 'abstract'

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
   

class AbstractRequirement(AbstractAudit):
   
    class Meta:
        abstract = True
        app_label = 'abstract'

    def __str__(self):
        return f"{self.code or '---'} - {self.description[:50]}"
    
    code = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    is_mandatory = models.BooleanField(default=True)

class ComplianceStatus(models.TextChoices):
    COMPLIANT = 'compliant', 'Compliant'
    NON_COMPLIANT = 'non_compliant', 'Non Compliant'
    NOT_APPLICABLE = 'not_applicable', 'Not Applicable'
    IN_PROGRESS = 'in_progress', 'In Progress'


class AbstractRequirementEvaluation(AbstractAudit):

    class Meta:
        abstract = True
        app_label = 'abstract'

    def __str__(self):
        return f"{self.status}"
    
    status = models.CharField(
        max_length=20,
        choices=ComplianceStatus.choices,
        default=ComplianceStatus.IN_PROGRESS
    )
    evidence = models.TextField(blank=True)  
    observations = models.TextField(blank=True)
    evaluation_date = models.DateField(default=timezone.now)
    evaluator = models.CharField(max_length=255, blank=True)  