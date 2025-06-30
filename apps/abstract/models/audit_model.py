from django.db import models

# Create your models here.
class Audit(models.Model):
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'Audit'
        verbose_name_plural = 'Audits'
    
    creation_date = models.DateTimeField(auto_now=True) # se registra una sola vez
    updated_date = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_active = models.BooleanField(default=True)