from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.training.models.course_trainer_model import CourseTrainer
from apps.rrhh.models.employee_model import Employee


# Create your models here.
class CourseTrainerEmployee(AbstractAudit):
    class Meta:
        app_label = "training"
        verbose_name = "course_trainer_employee"
        verbose_name_plural = "course_trainer_employees"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.id
        return str(cadena)

    course_trainer = models.ForeignKey(
        CourseTrainer,
        on_delete=models.CASCADE,
        verbose_name="curso",
        null=True,
        blank=True,
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="empleado",
        null=True,
        blank=True,
    )
    evaluation = models.IntegerField(
        verbose_name="evaluación", blank=True, null=True
    )
