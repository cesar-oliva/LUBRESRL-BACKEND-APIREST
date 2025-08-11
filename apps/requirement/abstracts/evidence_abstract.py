from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.requirement.models.requirement_regulatory_model import (
    RequirementRegulatory,
)
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from apps.requirement.enums.approval_choice_enum import ApprovalChoice
from apps.requirement.models.requirement_regulatory_model import (
    RequirementRegulatory,
)
from apps.supply.models.supplier_model import Supplier
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta


class AbstractEvidence(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "requirement"
        verbose_name = "requirement"
        verbose_name_plural = "requirements"
        ordering = ["issue_date"]

    def __str__(self):
        return f"{self.approval} - (Expires: {self.expiration_date})"

    requirement_regulatory = models.ForeignKey(
        RequirementRegulatory,
        on_delete=models.CASCADE,
        verbose_name="Requerimiento",
        null=True,
        blank=True,
    )

    issue_date = models.DateField(
        verbose_name="fecha de emisión", default=timezone.now
    )
    validity_in_days = models.PositiveIntegerField(
        default=365, verbose_name="validez en días"
    )
    supply = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name="%(class)s_supply",
        verbose_name="proveedor",
        null=True,
        blank=True,
    )
    expiration_date = models.DateField(
        verbose_name="vencimiento",
        null=True,
        blank=True,
    )
    approval = models.CharField(
        max_length=2,
        choices=ApprovalChoice.choices,
        default=ApprovalChoice.APPROVED,
        verbose_name="estado de aprobación",
    )
    notes = models.TextField(
        verbose_name="observaciones", max_length=200, blank=True, null=True
    )
    pdf_file = models.FileField(
        verbose_name="evidencia",
        upload_to=MediaPathBuilder(
            base_folder="documents",
            app_name="requirement",
            allowed_extensions=["pdf"],
        ),
        null=True,
        blank=True,
    )

    def clean(self):
        super().clean()

        if self.pdf_file and not self.pdf_file.name.lower().endswith(".pdf"):
            raise ValidationError("El archivo debe tener extensión .pdf")

        if self.issue_date and self.validity_in_days:
            expected_expiration = self.issue_date + timedelta(
                days=self.validity_in_days
            )
            if (
                self.expiration_date
                and self.expiration_date != expected_expiration
            ):
                raise ValidationError(
                    "La fecha de vencimiento no coincide con la validez."
                )

    def is_expired(self):
        return self.expiration_date < timezone.now().date()

    def is_about_to_expire(self, days=30):
        return self.expiration_date <= timezone.now().date() + timedelta(
            days=days
        )

    def days_remaining(self):
        return (self.expiration_date - timezone.now().date()).days

    @property
    def latest_inspection(self):
        if hasattr(self, "inspections"):
            return self.inspections.order_by("-expiration_date").first()
        return None

    @property
    def status(self):
        if self.approval == ApprovalChoice.APPROVED and not self.is_expired():
            return ApprovalChoice.APPROVED
        elif self.is_expired():
            return ApprovalChoice.NOT_APPROVED
        elif self.approval == ApprovalChoice.NA:
            return ApprovalChoice.NOT_APPROVED
        else:
            return ApprovalChoice.OBSERVED
