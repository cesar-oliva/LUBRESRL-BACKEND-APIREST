from django.db import models

# Create your models here.
class Audit(models.Model):
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'Audit'
        verbose_name_plural = 'Audits'
    
    dateCreation = models.DateTimeField(auto_now=True) # se registra una sola vez
    dateUpdated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    isActive = models.BooleanField(default=True)