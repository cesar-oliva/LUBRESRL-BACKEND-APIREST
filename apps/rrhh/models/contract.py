from django.db import models
from rrhh.models.employee import Employee
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.employmentAgreement import EmploymentAgreement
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
    typeContract = models.ForeignKey(TypeOfContract, on_delete=models.CASCADE)
    employmentAgreement = models.ForeignKey(EmploymentAgreement, on_delete=models.CASCADE)
    dateStart = models.DateField(blank=False, null=True)
    dateEnd = models.DateField(blank=True, null=True)

    def get_antique(self):
        today = datetime.now()
        
        # Asegurar que las fechas sean de tipo datetime
        if isinstance(self.dateStart, date) and not isinstance(self.dateStart, datetime):
            self.dateStart = datetime.combine(self.dateStart, datetime.min.time())
        if self.dateEnd and isinstance(self.dateEnd, date) and not isinstance(self.dateEnd, datetime):
            self.dateEnd = datetime.combine(self.dateEnd, datetime.min.time())
        
        if self.dateEnd:
            antique = self.dateEnd - self.dateStart 
        else:
            antique = today - self.dateStart
            
        antiqueYears = antique.days / 365.25
        return int(antiqueYears)