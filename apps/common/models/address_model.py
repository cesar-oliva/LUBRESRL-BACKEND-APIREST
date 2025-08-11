from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.town_model import Town


# Create your models here.
class Address(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "address"
        verbose_name_plural = "addresses"
        ordering = [
            "id",
        ]

    def __str__(self):
        return "{} {} ({})".format(
            self.street, self.number, self.additional_reference
        )

    town = models.ForeignKey(
        Town, on_delete=models.CASCADE, blank=True, null=True
    )
    street = models.CharField(
        verbose_name="calle", max_length=50, blank=True, null=False
    )
    number = models.CharField(
        verbose_name="número", max_length=10, blank=True, null=True
    )
    additional_reference = models.CharField(
        verbose_name="referencia adicional",
        max_length=100,
        blank=True,
        null=True,
    )
