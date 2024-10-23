from django.db import models
from api.models.gender import Gender


# Create your models here.
class Person(models.Model):
    class Meta:
        abstract = True
        app_label = 'api'
        verbose_name = 'person'
        verbose_name_plural = 'people'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    first_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='first name')
    last_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='last name')
    dni = models.CharField(max_length=8,blank=True, null=False, verbose_name='dni')
    birth_date = models.DateField() 
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email')