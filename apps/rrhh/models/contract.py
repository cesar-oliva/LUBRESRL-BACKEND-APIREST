from django.db import models
from rrhh.models.employee import Employee
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.models.socialSecurity import SocialSecurity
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
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name='empresa',blank=True, null=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='empleado',blank=True, null=True)
    type_contract = models.ForeignKey(TypeOfContract, on_delete=models.CASCADE, verbose_name='tipo de contrato')
    employment_agreement = models.ForeignKey(EmploymentAgreement, on_delete=models.CASCADE,verbose_name='convenio de trabajo')
    social_security= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE,verbose_name='obra social',blank=True, null=True)
    start_date = models.DateField(verbose_name='alta',blank=False, null=True)
    end_date = models.DateField(verbose_name='baja',blank=True, null=True)

    
    @property
    def number_file(self):
        return str(self.id).zfill(4)
    
    @property
    def get_antique(self):
        today = datetime.now()
        
        # Asegurar que las fechas sean de tipo datetime
        if isinstance(self.start_date, date) and not isinstance(self.start_date, datetime):
            self.start_date = datetime.combine(self.start_date, datetime.min.time())
        if self.end_date and isinstance(self.end_date, date) and not isinstance(self.end_date, datetime):
            self.end_date = datetime.combine(self.end_date, datetime.min.time())
        
        if self.end_date:
            antique = self.end_date - self.start_date 
        else:
            antique = today - self.start_date
            
        antique_years = antique.days / 365.25
        return int(antique_years)