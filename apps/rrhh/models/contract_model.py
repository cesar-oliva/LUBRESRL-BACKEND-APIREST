from django.db import models
from datetime import date
from datetime import date, datetime
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.rrhh.models.social_security_model import SocialSecurity
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.enterprise_model import Enterprise
from apps.rrhh.services.antiqueCalculatorService import (
    StandardAntiqueCalculator,
)


# Create your models here.
class Contract(AbstractAudit):
    class Meta:
        app_label = "rrhh"
        verbose_name = "contract"
        verbose_name_plural = "contracts"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.id
        return str(cadena)

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        verbose_name="empleado",
        blank=True,
        null=True,
    )
    type_contract = models.ForeignKey(
        TypeOfContract,
        on_delete=models.CASCADE,
        verbose_name="tipo de contrato",
    )
    employment_agreement = models.ForeignKey(
        EmploymentAgreement,
        on_delete=models.CASCADE,
        verbose_name="convenio de trabajo",
    )
    social_security = models.ForeignKey(
        SocialSecurity,
        on_delete=models.CASCADE,
        verbose_name="obra social",
        blank=True,
        null=True,
    )
    start_date = models.DateField(verbose_name="alta", blank=False, null=True)
    end_date = models.DateField(verbose_name="baja", blank=True, null=True)

    def save(self, *args, **kwargs):
        end_date = self.end_date
        if isinstance(end_date, datetime):
            end_date = end_date.date()

        if end_date and end_date <= date.today():
            self.is_active = False
        else:
            self.is_active = True
            
        super().save(*args, **kwargs)
        
    @property
    def get_number_file(self):
        return str(self.id).zfill(4)
