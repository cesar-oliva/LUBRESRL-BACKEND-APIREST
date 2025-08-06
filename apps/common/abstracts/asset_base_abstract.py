from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.department_model import Department
from django.core.validators import MinLengthValidator

class AbstractAsset(AbstractAudit):
 
    class Meta:
        abstract = True
        app_label = 'common'
        verbose_name = "asset"
        verbose_name_plural = "assets"


    def __str__(self):
        return f"{self.code} - {self.name}"
    
    business_unit = models.ForeignKey(
        BusinessUnit,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name="Negocio",
    )
    department = models.ForeignKey(
        Department,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name="Departamento",
    )
    acquisition_date = models.DateField(verbose_name= "fecha compra")

    
    