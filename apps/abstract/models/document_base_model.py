from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit
from apps.enterprise.models.business_unit_model import BusinessUnit  
from django.utils import timezone
from datetime import timedelta

class AbstractDocument(AbstractAudit):
    
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'document'
        verbose_name_plural = 'documents'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - {self.business_unit.name} (Expires: {self.expiration_date})"

    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    name = models.CharField(max_length=255, verbose_name='documento')
    issue_date = models.DateField(verbose_name='fecha de emisión')
    validity_days = models.PositiveIntegerField(verbose_name='días de validez')
   
    def is_expired(self):
        return self.expiration_date < timezone.now().date()

    def is_about_to_expire(self, days=30):
        return self.expiration_date <= timezone.now().date() + timedelta(days=days)

    def days_remaining(self):
        return (self.expiration_date - timezone.now().date()).days
    