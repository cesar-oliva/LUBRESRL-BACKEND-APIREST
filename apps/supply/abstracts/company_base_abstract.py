from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.town_model import Town
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.tax_regime_choice_enum import TaxRegimeChoice
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from django.core.validators import MinValueValidator, MaxValueValidator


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

    document_type = models.IntegerField(
        choices=DocumentTypeChoice.choices,
        default=DocumentTypeChoice.CUIT,
        verbose_name="tipo de documento"
    )
    document_number = models.CharField(
        primary_key=True, verbose_name="número de documento", editable=True, max_length=11
    )
   
    tax_condition = models.IntegerField(
        verbose_name="condición tributaria",
        choices=TaxConditionChoice.choices,
        default=TaxConditionChoice.REGISTERED,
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
    website = models.URLField(verbose_name="website", blank=True, null=True)
    phone = models.CharField(
        max_length=15, verbose_name="telefono", blank=True, null=True
    )
    email = models.EmailField(verbose_name="email", blank=True, null=True)
    contact_person = models.CharField(
        max_length=255, verbose_name="contacto", blank=True, null=True
    )
    regime_code = models.IntegerField(
            choices=TaxRegimeChoice.choices,
            default=TaxRegimeChoice.ALIENATION_OF_BS_CHANGE_AND_BS_FURNITURE,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(999)
            ],
            verbose_name="código de régimen",
            blank=True
    )
    suspended_subjects = models.IntegerField(
            choices=SuspendedSubjectsChoice.choices,
            default=SuspendedSubjectsChoice.NONE,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(9)
            ],
            verbose_name="sujeto suspendido",
            blank=True
    )
    
