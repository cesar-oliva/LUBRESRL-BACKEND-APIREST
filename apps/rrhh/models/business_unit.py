from django.db import models

# Create your models here.
class BusinessUnit(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'businessUnit'
        verbose_name_plural = 'businessUnits'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    code = models.CharField(max_length=5,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='description')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)

    