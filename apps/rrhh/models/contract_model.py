from django.db import models, transaction
from datetime import date, datetime
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.rrhh.models.social_security_model import SocialSecurity
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class Contract(AbstractAudit):
    """
    Contract Model

    Responsabilidad:
        - Gestiona contratos laborales
        - Genera legajo incremental por convenio
        - Controla estado activo/inactivo
    """

    class Meta:
        app_label = "rrhh"
        verbose_name = "contract"
        verbose_name_plural = "contracts"
        ordering = ["id"]

    def __str__(self):
        return str(self.id)
    
    employee_record_number = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True,
        verbose_name="legajo",
        editable=False
    )
    
    business_unit= models.ForeignKey(
        BusinessUnit,
        on_delete=models.CASCADE,
        verbose_name="unidad de negocio",
        blank=True,
        null=True,
    )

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
            from apps.rrhh.services.contract_domain_service import ContractDomainService

            if not self.employee_record_number:
                self.employee_record_number = ContractDomainService.generate_employee_record_number(self)

            self.is_active = ContractDomainService.is_contract_active(self)

            super().save(*args, **kwargs)