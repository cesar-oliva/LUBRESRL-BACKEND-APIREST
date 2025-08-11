from django.db import models
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.workstation_model import Workstation
from apps.rrhh.models.contract_model import Contract
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Department(AbstractAudit):
    class Meta:
        app_label = "enterprise"
        verbose_name = "department"
        verbose_name_plural = "departments"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.description
        return cadena

    description = models.CharField(
        max_length=50, blank=False, null=False, verbose_name="area"
    )
    business_unit = models.ManyToManyField(
        BusinessUnit,
        verbose_name="unidad de negocio",
        through="WorkstationRotation",
        blank=True,
    )
    workstation = models.ManyToManyField(
        Workstation,
        verbose_name="puesto",
        through="WorkstationRotation",
        blank=True,
    )
    contract = models.ManyToManyField(
        Contract,
        verbose_name="contrato",
        through="WorkstationRotation",
        blank=True,
    )
