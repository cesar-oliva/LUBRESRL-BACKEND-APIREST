from django.db import models
from datetime import date
from rrhh.models.employee import Employee
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.models.socialSecurity import SocialSecurity
from abstract.models.audit import Audit
from company.models.company import Company
from rrhh.services.antiqueCalculator import StandardAntiqueCalculator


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

    def save(self, *args, **kwargs):
        if self.end_date and self.end_date <= date.today():
            self.is_active = False
        else:
            self.is_active = True
        super().save(*args, **kwargs)
    
    @property
    def get_number_file(self):
        return str(self.id).zfill(4)
    
    @property
    def get_antique(self):
        antique = StandardAntiqueCalculator()
        return antique.calculate(self.start_date, self.end_date)
    



    
    