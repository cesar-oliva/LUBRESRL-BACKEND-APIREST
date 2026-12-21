from django.db import models
from .preventive_task_model import PreventiveTask
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class PreventiveExecution(AbstractAudit):

    class Meta:
        app_label = "maintenance"
        verbose_name = "preventive execution"
        verbose_name_plural = "preventive executions"

    def __str__(self):
        return f"{self.task.name} - {self.execution_date}"
    
    task = models.ForeignKey(PreventiveTask, on_delete=models.CASCADE, related_name='executions')
    execution_date = models.DateField()
    performed_by = models.CharField(max_length=100)
    next_due_date = models.DateField(blank=True, null=True)
    comments = models.TextField(blank=True, null=True)
