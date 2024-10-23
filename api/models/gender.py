from django.db import models

# Create your models here.
class Gender(models.Model):
    class Meta:
        app_label = 'api'
        verbose_name = 'gender'
        verbose_name_plural = 'genders'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    description = models.CharField(max_length=25,blank=False, null=False, verbose_name='gender')

    