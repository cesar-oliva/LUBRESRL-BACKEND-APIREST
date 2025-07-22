from django.db import models
from apps.enterprise.models.department_business_unit_model import DepartmentBusinessUnit
from apps.abstract.models.audit_base_model import AbstractAudit
from datetime import date

HYDRAULIC_VALID_YEARS = 1  # Puedes cambiar este valor según la norma

class FireExtinguisherStatus(models.TextChoices):
    TO_UPDATE = 'TO_UPDATE', 'To Update' #actualizar
    VALID = 'VALID', 'Valid' #valido
    EXPIRED = 'EXPIRED', 'Expired' #vencido
    OUT_OF_SERVICE = 'OUT_OF_SERVICE', 'Out of Service' #fuera de servicio
    
class FireExtinguisher(AbstractAudit):

    def __str__(self):
        return f"{self.kind} - {self.serial_number} at {self.location}"

    class Meta:
        ordering = ['serial_number']
        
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
    hydraulic_test_year = models.PositiveIntegerField(verbose_name='P.H.', null=True, blank=True)
    validity_in_days = models.PositiveIntegerField(verbose_name='Validez en días', default=365)
    
    @property
    def latest_inspection(self):
        return self.inspections.order_by('-expiration_date').first()

    @property
    def status(self):
        if not self.is_active:
            return FireExtinguisherStatus.OUT_OF_SERVICE

        current_year = date.today().year

        if self.hydraulic_test_year:
            years_since_test = current_year - self.hydraulic_test_year

            if years_since_test > HYDRAULIC_VALID_YEARS:
                return FireExtinguisherStatus.EXPIRED
            elif years_since_test == HYDRAULIC_VALID_YEARS:
                return FireExtinguisherStatus.TO_UPDATE

        inspection = self.latest_inspection
        if inspection and inspection.expiration_date:
            days_to_expire = (inspection.expiration_date - date.today()).days
            if days_to_expire < 0:
                return FireExtinguisherStatus.EXPIRED
            elif days_to_expire <= 15:
                return FireExtinguisherStatus.TO_UPDATE
            else:
                return FireExtinguisherStatus.VALID

        return FireExtinguisherStatus.VALID