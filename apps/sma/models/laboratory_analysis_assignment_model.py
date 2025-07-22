from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis
from apps.enterprise.models.department_business_unit_model import DepartmentBusinessUnit
from datetime import date


class LaboratoryAnalysisStatus(models.TextChoices):
    TO_UPDATE = 'TO_UPDATE', 'To Update' #actualizar
    VALID = 'VALID', 'Valid' #valido
    EXPIRED = 'EXPIRED', 'Expired' #vencido
    OUT_OF_SERVICE = 'OUT_OF_SERVICE', 'Out of Service' #fuera de servicio

class LaboratoryAnalysisAssignment(AbstractAudit):

    class Meta:
        unique_together = ('laboratory_analysis', 'department_business_unit')  # evita duplicados

    def __str__(self):
        return f"{self.laboratory_analysis} en {self.department_business_unit}"
    
    laboratory_analysis = models.ForeignKey(LaboratoryAnalysis, on_delete=models.CASCADE)
    department_business_unit = models.ForeignKey(DepartmentBusinessUnit, on_delete=models.CASCADE)

    sampling_point = models.CharField(max_length=100, verbose_name='Punto de muestreo')
    usage = models.CharField(max_length=50, verbose_name='Uso')
    water_supply_system = models.CharField(max_length=100, verbose_name='Sistema de Provisión de Agua')
    validity_in_days = models.PositiveIntegerField(default=365, verbose_name='Validez en días')
          
    @property
    def latest_inspection(self):
        return self.inspections.order_by('-expiration_date').first()

    @property
    def status(self):
        if not self.is_active:
            return LaboratoryAnalysisStatus.OUT_OF_SERVICE

        current_year = date.today().year

        inspection = self.latest_inspection
        if inspection and inspection.expiration_date:
            days_to_expire = (inspection.expiration_date - date.today()).days
            if days_to_expire < 0:
                return LaboratoryAnalysisStatus.EXPIRED
            elif days_to_expire <= 15:
                return LaboratoryAnalysisStatus.TO_UPDATE
            else:
                return LaboratoryAnalysisStatus.VALID

        return LaboratoryAnalysisStatus.VALID