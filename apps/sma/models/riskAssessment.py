from django.db import models
from datetime import date
from abstract.models.audit import Audit
from company.models.company import Company
from company.models.department import Department
from rrhh.models.employee import Employee
from django.core.exceptions import ValidationError
import uuid
import os


class RiskAssessment(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'riskAssessment'
        verbose_name_plural = 'risksAssessments'
        ordering = ['id']

    def renameImageWithGuid(instance, filename):
        ext = filename.split('.')[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join('media/images', unique_name)
    
    RISK_CHOICES = [
        ('AI', 'Acto Inseguro'),
        ('CI', 'Condición Insegura')
    ]
    
    LEVEL_CHOICES = [
        ('B', 'Bajo'),
        ('M', 'Medio'),
        ('A', 'Alto')
        
    ]
    
    AUDIT_CHOICES = [
        ('AI', 'Auditoria Interna'),
        ('AE', 'Auditoria Externa')
    ]
    
    def __str__(self):
        return str(self.description)

    company = models.ForeignKey(Company, on_delete=models.CASCADE,null=True, blank=True)
    dateOfDiscovery = models.DateField(verbose_name='Fecha', blank=False, null=True)
    description = models.TextField(verbose_name='Descripción', max_length=200, blank=False, null=False)
    typeOfRisk = models.CharField(verbose_name='Tipo de Riesgo', max_length=2, choices=RISK_CHOICES, default='CI', blank=True, null=False)
    riskLevel = models.CharField(verbose_name='Nivel de Riesgo', max_length=1, choices=LEVEL_CHOICES, default='B', blank=True, null=False)
    riskImage = models.ImageField(upload_to=renameImageWithGuid,verbose_name='Evidencia',blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE,verbose_name='Area Afectada', null=True, blank=True)
    origin = models.CharField(verbose_name='Origen', max_length=2, choices=AUDIT_CHOICES, default='AI', blank=True, null=False)
    observations = models.TextField(verbose_name='Observaciones', max_length=200, blank=False, null=False)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='Auditor', null=True, blank=True)
    externalAuditor = models.CharField(verbose_name='Institución Externa', max_length=200, blank=True, null=True)
    auditor = models.CharField(verbose_name='Auditor', max_length=80, blank=True, null=False)
    dateClosingRisk= models.DateField(verbose_name='Fecha de Cierre', blank=True, null=True)

    def clean(self):
        # Validación para permitir solo uno de los dos campos: 'employee' o 'externalAuditor'
        if self.origin == 'AI':  # Si es Auditoría Interna
            if not self.employee:
                raise ValidationError('Debe seleccionar un empleado activo para auditoría interna.')
            if self.employee and not self.employee.is_Active:
                raise ValidationError('El empleado seleccionado debe estar activo.')
            if self.externalAuditor:
                raise ValidationError('No se debe ingresar una persona o institución externa cuando el origen es Auditoría Interna.')
        
        elif self.origin == 'AE':  # Si es Auditoría Externa
            if not self.externalAuditor:
                raise ValidationError('Debe ingresar la persona o institución externa para auditoría externa.')
            if self.employee:
                raise ValidationError('No se debe ingresar un empleado cuando el origen es Auditoría Externa.')

        # Validación para asegurarse de que la fecha de descubrimiento no esté en el futuro
        if self.dateOfDiscovery > date.today():
            raise ValidationError("La fecha de levantamiento no puede ser futura.")
        
        # Llamamos al método de limpieza original
        super().clean()


    def save(self, *args, **kwargs):
        self.full_clean()  # Esto llama al método clean() antes de guardar
        super().save(*args, **kwargs)

    def get_filename(self):
        return os.path.basename(self.riskImage.name)
    
    get_filename.short_description = 'Imagen' # Esto le pone un nombre más legible en el admin