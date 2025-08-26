from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.town_model import Town
from apps.supply.enums.condition_code_choice_enum import ConditionCodeChoice


# Create your models here.
class AbstractCompany(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "supply"
        verbose_name = "company"
        verbose_name_plural = "companies"
        ordering = [
            "cuit",
        ]

    def __str__(self):
        return "{}, {}".format(self.last_name, self.first_name)

    cuit = models.CharField(
        primary_key=True, verbose_name="cuit", editable=True, max_length=11
    )
   
    condition = models.CharField(
        verbose_name="condición tributaria",
        max_length=2,
        default="RI",
        choices=ConditionCodeChoice.choices,
        blank=True,
        null=True,
    )
    name = models.CharField(
        max_length=190, blank=False, null=False, verbose_name="nombre"
    )
    street = models.CharField(
        max_length=40, blank=False, null=False, verbose_name="dirección"
    )
    number = models.IntegerField(
        default=0, blank=True, null=True, verbose_name="número"
    )
    town = models.ForeignKey(
        Town,
        on_delete=models.CASCADE,
        verbose_name="localidad",
        blank=True,
        null=True,
    )
    phone = models.CharField(
        max_length=15, verbose_name="telefono", blank=True, null=True
    )
    email = models.EmailField(verbose_name="email", blank=True, null=True)
    website = models.URLField(verbose_name="website", blank=True, null=True)
    contact_person = models.CharField(
        max_length=255, verbose_name="contacto", blank=True, null=True
    )
