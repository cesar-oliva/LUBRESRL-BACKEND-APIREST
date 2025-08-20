from django.db import models
from apps.rrhh.abstracts.absence_base_abstract import AbstractAbsence
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.enums.justification_choice_enum import JustificationChoice
from apps.common.utils.media_path_builder_util import MediaPathBuilder



class MedicalAbsence(AbstractAbsence):

    class Meta:
        app_label = "rrhh"
        verbose_name = "medical absence"
        verbose_name_plural = "medical absences"

    def __str__(self):
        return f"{self.contract} - {self.absence_type} ({self.start_date} to {self.end_date})"

    contract = models.ForeignKey(Contract, on_delete=models.CASCADE)
    justification = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=JustificationChoice.choices,
        default=JustificationChoice.PENDING,
    )
    pdf_file = models.FileField(
        verbose_name="evidencia",
        upload_to=MediaPathBuilder(
            base_folder="documents",
            app_name="rrhh",
            allowed_extensions=["pdf"],
        ),
        null=True,
        blank=True,
    )
