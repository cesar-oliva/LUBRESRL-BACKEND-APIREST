# from django.db import models
# from apps.enterprise.models.business_unit_model import BusinessUnit
# from apps.enterprise.models.workstation_model import Workstation
# from apps.rrhh.models.contract_model import Contract
# from apps.enterprise.models.department_model import Department
# from apps.common.abstracts.audit_base_abstract import AbstractAudit


# # Create your models here.
# class WorkstationRotation(AbstractAudit):
#     class Meta:
#         app_label = "enterprise"
#         verbose_name = "workstation rotation"
#         verbose_name_plural = "workstation rotations"
#         ordering = [
#             "id",
#         ]

#     def __str__(self):
#         cadena = str(self.id)
#         return cadena

#     contract = models.ForeignKey(
#         Contract,
#         on_delete=models.CASCADE,
#         verbose_name="contrato",
#         null=True,
#         blank=True,
#     )
#     business_unit = models.ForeignKey(
#         BusinessUnit,
#         on_delete=models.CASCADE,
#         verbose_name="unidad de negocio",
#     )
#     department = models.ForeignKey(
#         Department,
#         on_delete=models.CASCADE,
#         verbose_name="area",
#         null=True,
#         blank=True,
#     )
#     workstation = models.ForeignKey(
#         Workstation, on_delete=models.CASCADE, verbose_name="puesto"
#     )
#     dateStart = models.DateField(
#         verbose_name="inicio", blank=False, null=False
#     )
#     dateEnd = models.DateField(verbose_name="fin", blank=True, null=True)
