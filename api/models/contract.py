from django.db import models
from api.models.employee import Employee
from api.models.typeContract import TypeContract
from api.models.laborAgreement import LaborAgreement


# Create your models here.
class Contract(models.Model):
    class Meta:
        app_label = 'api'
        verbose_name = 'contract'
        verbose_name_plural = 'contracts'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    typeContract = models.ForeignKey(TypeContract, on_delete=models.CASCADE)
    laborAgreement = models.ForeignKey(LaborAgreement, on_delete=models.CASCADE)
    date_start = models.DateField()
    date_end = models.DateField()
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)