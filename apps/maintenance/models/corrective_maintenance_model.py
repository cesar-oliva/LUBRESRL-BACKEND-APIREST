from django.db import models
from .equipment_model import Equipment
from apps.common.abstracts.audit_base_abstract import AbstractAudit

class CorrectiveMaintenance(AbstractAudit):

    class Meta:
        app_label = "maintenance"
        verbose_name = "corrective maintenance"
        verbose_name_plural = "corrective maintenances"
        

    def __str__(self):
        return f"{self.equipment.name} - {self.failure_date}"
    
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='corrective_maintenances')
    failure_date = models.DateField()
    failure_description = models.TextField()
    solution_description = models.TextField(blank=True, null=True)
    repaired_by = models.CharField(max_length=100, blank=True, null=True)
    downtime = models.DurationField(blank=True, null=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    repair_date = models.DateField(blank=True, null=True)