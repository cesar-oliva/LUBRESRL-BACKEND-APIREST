from django.db import models
from datetime import date
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.department_model import Department
from apps.requirement.models.requirement_regulatory_model import (
    RequirementRegulatory,
)
from apps.supply.models.supplier_model import Supplier


class AbstractEquipment(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "equipment"
        verbose_name_plural = "equipments"

    def __str__(self):
        return f"{self.code} - {self.name}"


    requirement_regulatory = models.ForeignKey(
        RequirementRegulatory,
        on_delete=models.CASCADE,
        verbose_name="Requerimiento",
        null=True,
        blank=True,
    )
        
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
    acquisition_date = models.DateField(
        verbose_name="fecha compra", null=True, blank=True
    )
    supply = models.ForeignKey(
        Supplier,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_supply",
        verbose_name="proveedor",
    )

    @property
    def antiguedad(self):
        if self.acquisition_date:
            today = date.today()
            delta = today - self.acquisition_date
            return delta.days // 365  # Años aproximados
        return None
