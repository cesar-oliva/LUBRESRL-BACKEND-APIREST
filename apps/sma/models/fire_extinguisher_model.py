from django.db import models
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.department_business_unit_model import DepartmentBusinessUnit
from apps.abstract.models.audit_model import Audit

class FireExtinguisherStatus(models.TextChoices):
    TO_UPDATE = 'TO_UPDATE', 'To Update' #actualizar
    VALID = 'VALID', 'Valid' #valido
    EXPIRED = 'EXPIRED', 'Expired' #vencido
    OUT_OF_SERVICE = 'OUT_OF_SERVICE', 'Out of Service' #fuera de servicio
    
class FireExtinguisher(Audit):

    def __str__(self):
        return f"{self.kind} - {self.serial_number} at {self.location}"

    class Meta:
        ordering = ['expiration_date']
        
    kind = models.CharField(verbose_name='clase',max_length=20)  
    serial_number = models.CharField(verbose_name='serie',max_length=50)
    weight_kg = models.DecimalField(verbose_name='Kg',max_digits=5, decimal_places=2)  
    brand = models.CharField(verbose_name='marca',max_length=50)
    iso_code = models.CharField(verbose_name='iso',max_length=20)  
    department_business_unit = models.ForeignKey(
        DepartmentBusinessUnit,
        on_delete=models.CASCADE,
        verbose_name='Unidad/Departamento'
    )
    location = models.CharField(verbose_name='ubicación',max_length=100)  
    hydraulic_test_date = models.DateField(verbose_name='Prueba Hidraulica')
    expiration_date = models.DateField(verbose_name='vencimiento')
    status = models.CharField(
        verbose_name='estado',
        max_length=30,
        choices=FireExtinguisherStatus.choices,
        default=FireExtinguisherStatus.TO_UPDATE
    )