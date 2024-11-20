from django.db import models
from rrhh.models.models_employee import Employee
from rrhh.models.models_type_of_contract import TypeOfContract
from rrhh.models.models_labor_agreement import LaborAgreement
from datetime import datetime,timedelta


# Create your models here.
class Contract(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'contract'
        verbose_name_plural = 'contracts'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    type_contract = models.ForeignKey(TypeOfContract, on_delete=models.CASCADE)
    labor_agreement = models.ForeignKey(LaborAgreement, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=True)
    date_end = models.DateField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
    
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
        