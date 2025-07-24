from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.supplier_model import Supplier
from apps.requirement.model.requirement_regulatory_model import RequirementRegulatory
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from apps.common.enums.approval_status_enum import ApprovalStatus
from apps.report.models.report_supplier_model import ReportSupplier
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

class AbstractReport(AbstractAudit):

    class Meta:
        abstract = True
        app_label = 'report'
        verbose_name = 'report'
        verbose_name_plural = 'reports'
        ordering = ['issue_date']
    
    def __str__(self):
        return f"{self.approval} - (Expires: {self.expiration_date})"

    requirement_regulatory = models.ForeignKey(
        RequirementRegulatory, 
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='reports',
        verbose_name='requerimiento'
    )
    suppliers = models.ManyToManyField(
        Supplier,
        through=ReportSupplier,
        related_name='reports',
        verbose_name='proveedores'
    )
    issue_date = models.DateField(verbose_name='fecha de emisión', null=True, blank=True, default=timezone.now)
    validity_in_days = models.PositiveIntegerField(default=365, verbose_name='validez_días')
    expiration_date = models.DateField(verbose_name='vencimiento',blank=True, null=True)
    approval = models.CharField(
        max_length=2,
        choices=ApprovalStatus.choices,
        verbose_name='estado_aprobación',
        null=True, blank=True,
    )
    notes = models.TextField(verbose_name='observaciones', max_length=200, blank=True, null=True)
    pdf_file = models.FileField(verbose_name='evidencia',
                        upload_to=MediaPathBuilder(
                        base_folder="documents",
                        app_name="sma",
                        allowed_extensions=["pdf"]
                    ),null=True,blank=True)
    
   
    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith('.pdf'):
            raise ValidationError("El archivo debe tener extensión .pdf")

    def is_expired(self):
        return self.expiration_date < timezone.now().date()

    def is_about_to_expire(self, days=30):
        return self.expiration_date <= timezone.now().date() + timedelta(days=days)

    def days_remaining(self):
        return (self.expiration_date - timezone.now().date()).days
    
    @property
    def latest_inspection(self):
        if hasattr(self, 'inspections'):
            return self.inspections.order_by('-expiration_date').first()
        return None

    @property
    def status(self):
        if self.approval == ApprovalStatus.APPROVED and not self.is_expired():
            return ApprovalStatus.APPROVED
        elif self.is_expired():
            return ApprovalStatus.NOT_APPROVED
        elif self.approval == ApprovalStatus.NA:
            return ApprovalStatus.NOT_APPROVED
        else:
            return ApprovalStatus.OBSERVED

    