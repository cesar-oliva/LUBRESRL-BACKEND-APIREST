from django.db import models
from django.core.exceptions import ValidationError
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.address_model import Address
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.supply.enums.taxpayer_type_choice_enum import TaxPayerTypeChoice
from django.core.exceptions import ValidationError


# Create your models here.
class AbstractCompany(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "supply"
        verbose_name = "company"
        verbose_name_plural = "companies"
        ordering = [
            "document_number",
        ]

    def __str__(self):
        return "{}, {}".format(self.last_name, self.first_name)

    document_type = models.IntegerField(
        choices=DocumentTypeChoice.choices,
        default=DocumentTypeChoice.CUIT,
        verbose_name="tipo de documento"
    )
    document_number = models.CharField(
        primary_key=True, verbose_name="número de documento", max_length=11
    )
   
    tax_condition = models.IntegerField(
        verbose_name="condición tributaria",
        choices=TaxConditionChoice.choices,
        default=TaxConditionChoice.REGISTERED,
    )
    tax_payer = models.CharField(
        max_length=2,
        verbose_name="Tipo de convenio",
        choices=TaxPayerTypeChoice.choices,
        default=TaxPayerTypeChoice.LOCAL_AGREEMENT,
    )
    name = models.CharField(
        max_length=190, blank=False, null=False, verbose_name="nombre"
    )
    addresses = models.ManyToManyField(
        Address,
        through="CompanyAddress",   # tabla intermedia
        related_name="%(class)s_addresses"
    )
    website = models.URLField(verbose_name="website", blank=True, null=True)
    phone = models.CharField(
        max_length=10, verbose_name="telefono", blank=True, null=True
    )
    email = models.EmailField(verbose_name="email", blank=True, null=True)
    contact_person = models.CharField(
        max_length=255, verbose_name="contacto", blank=True, null=True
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
      
    def clean(self):
        super().clean()
        
        if self.document_number is None:
            raise ValidationError({'document_number' :'The document number is mandatory'})
        
        if len(self.document_number) != 11:
            raise ValidationError({'document_number': 'The document number must have exactly 11 characters.'})
        
        if len(self.phone) != 10:
            raise ValidationError({'phone': 'The phone number must have exactly 10 characters example: 3814192479'})





# blank
# blank=False → obligatorio en formularios / validaciones de Django (no se puede dejar vacío).
# blank=True → se permite dejar vacío en formularios y validaciones.
# null
# null=False → el campo no puede ser NULL en la base de datos.
# null=True → se permite que sea NULL en la base de datos.