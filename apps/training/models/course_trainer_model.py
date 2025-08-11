from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.training.models.trainer_model import Trainer
from apps.training.models.course_model import Course


# Create your models here.
class CourseTrainer(AbstractAudit):
    class Meta:
        app_label = "training"
        verbose_name = "course_trainer"
        verbose_name_plural = "course_trainers"
        ordering = [
            "id",
        ]

    def __str__(self):
        return "{}- {}".format(self.performed_date, self.course)

    period = models.CharField(
        verbose_name="año", max_length=4, blank=True, null=False
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        verbose_name="curso",
        null=True,
        blank=True,
    )
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="entrenador",
    )
    performed_date = models.DateField(
        verbose_name="realizado", blank=False, null=False
    )
    start_time = models.DurationField(verbose_name="inicio")
    end_time = models.DurationField(verbose_name="cierre")
