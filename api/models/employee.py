from django.db import models
from api.models.gender import Gender
from api.models.socialSecurity import SocialSecurity

# Create your models here.
class Employee(models.Model):
    class Meta:
        app_label = 'api'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
        ordering = ['cuil',]

    def __str__(self):
        cadena = (self.cuil)
        return cadena
    
    cuil = models.CharField(editable=True, max_length=11, verbose_name='cuil')
    dni = models.CharField(max_length=8,blank=True, null=False, verbose_name='dni')
    birth_date = models.DateField() 
    first_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='first name')
    last_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='last name')
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    socialSecurity= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)