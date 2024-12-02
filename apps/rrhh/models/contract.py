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

    
    def get_vacation(self):
        if datetime.now().year - self.date_start.year < 5:
            return  14
        if datetime.now().year - self.date_start.year < 10:
            return  21
        if datetime.now().year - self.date_start.year < 20:
            return  28
        if datetime.now().year - self.date_start.year >= 20:
            return  35
    
    def get_antique(self):
        if self.is_Active:
            return str(datetime.now().year - self.date_start.year)+" years"
        else:
            return str(self.date_end.year - self.date_start.year)+" years"
        
    def set_vacation(self):
        return get_vacation()
        