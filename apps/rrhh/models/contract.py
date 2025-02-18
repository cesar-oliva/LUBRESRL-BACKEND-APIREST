from django.db import models
from rrhh.models.employee import Employee
from rrhh.models.type_of_contract import TypeOfContract
from rrhh.models.employment_agreement import EmploymentAgreement
from datetime import datetime, date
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
    employment_agreement = models.ForeignKey(EmploymentAgreement, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=True)
    date_end = models.DateField(blank=True, null=True)

    def get_antique(self):
        today = datetime.now()
        
        # Asegurar que las fechas sean de tipo datetime
        if isinstance(self.date_start, date) and not isinstance(self.date_start, datetime):
            self.date_start = datetime.combine(self.date_start, datetime.min.time())
        if self.date_end and isinstance(self.date_end, date) and not isinstance(self.date_end, datetime):
            self.date_end = datetime.combine(self.date_end, datetime.min.time())
        
        if self.date_end:
            antique = self.date_end - self.date_start 
        else:
            antique = today - self.date_start
            
        antique_years = antique.days / 365.25
        return int(antique_years)