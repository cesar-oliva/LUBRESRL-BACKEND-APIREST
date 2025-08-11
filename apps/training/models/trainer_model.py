from django.db import models
from apps.common.abstracts.person_base_abstract import AbstractPerson


# Create your models here.
class Trainer(AbstractPerson):
    class Meta:
        app_label = "training"
        verbose_name = "trainer"
        verbose_name_plural = "trainers"
        ordering = [
            "id",
        ]

    def __str__(self):
        return "{}, {}".format(self.last_name, self.first_name)

    profession = models.CharField(verbose_name="profesión", max_length=50)
    enrollment = models.CharField(
        verbose_name="matricula", max_length=6, blank=True, null=True
    )
    expiration = models.DateField(
        verbose_name="vencimiento", blank=True, null=True
    )
