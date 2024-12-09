from django.db import models
from rrhh.models.employee import Employee
from rrhh.models.type_of_contract import TypeOfContract
from rrhh.models.labor_agreement import LaborAgreement
from datetime import datetime,timedelta
from abstract.models.audit import Audit
from company.models.company import Company


# Create your models here.
class Contract(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'contract'
        verbose_name_plural = 'contracts'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    type_contract = models.ForeignKey(TypeOfContract, on_delete=models.CASCADE)
    labor_agreement = models.ForeignKey(LaborAgreement, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=True)
    date_end = models.DateField(blank=True, null=True)
