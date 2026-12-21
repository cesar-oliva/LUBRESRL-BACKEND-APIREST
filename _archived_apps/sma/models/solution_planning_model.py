from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.sma.models.task_to_do_model import TaskToDo
from apps.rrhh.models.employee_model import Employee
import uuid
import os


class SolutionPlanning(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "solution_planning"
        verbose_name_plural = "solution_plannings"
        ordering = ["id"]

    def rename_image_with_guid(instance, file_name):
        ext = file_name.split(".")[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join("images/sma", unique_name)

    def __str__(self):
        return str(self.observations)

    task = models.ForeignKey(
        TaskToDo,
        on_delete=models.CASCADE,
        verbose_name="tarea",
        null=True,
        blank=True,
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="responsable",
        null=True,
        blank=True,
    )
    # externalResponsibleImplementation = models.ForeignKey(proveedor.Proveedor, on_delete=models.CASCADE,verbose_name='Responsable Externo')
    task_image = models.ImageField(
        upload_to=rename_image_with_guid, verbose_name="evidencia", blank=True
    )
    observations = models.TextField(
        verbose_name="trabajo realizado",
        max_length=200,
        blank=False,
        null=False,
    )
    closing_planning_date = models.DateField(
        verbose_name="cierre", blank=False, null=True
    )
