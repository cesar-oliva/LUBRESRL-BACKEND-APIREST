from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from django.utils import timezone
from datetime import timedelta


class AbstractReport(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "report"
        verbose_name_plural = "reports"
        ordering = ["issue_date"]

    def __str__(self):
        return f"{self.result} - (Expires: {self.expiration_date})"

    issue_date = models.DateField(
        verbose_name="fecha de emisión",
        null=True,
        blank=True,
        default=timezone.now,
    )
    expiration_date = models.DateField(
        verbose_name="vencimiento", blank=True, null=True
    )
    result = models.CharField(
        max_length=2,
        choices=[
            ("A", "Approved"),
            ("AO", "Approved with Observation"),
            ("O", "Observed"),
            ("NA", "Not Approved"),
        ],
        verbose_name="resultado",
        null=True,
        blank=True,
    )
    notes = models.TextField(
        verbose_name="observaciones", max_length=200, blank=True, null=True
    )

    def is_expired(self):
        return self.expiration_date < timezone.now().date()

    def is_about_to_expire(self, days=30):
        return self.expiration_date <= timezone.now().date() + timedelta(
            days=days
        )

    def days_remaining(self):
        return (self.expiration_date - timezone.now().date()).days
