from django.db import models
from common.models.models_gender import Gender
from rrhh.models.models_social_security import SocialSecurity
from datetime import datetime,timedelta
from django.utils.html import format_html


# Create your models here.
class Employee(models.Model):
    class Meta:
        app_label = 'rrhh'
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
    social_security= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
    
    def get_age(self):
        return  datetime.now().year - self.birth_date.year
    
    def set_age(self):
        if self.get_age() > 60:
            return  format_html('<span style="color: yelow;">{0}</span>'.format(self.get_age()))
        else:
            return  format_html('<span style="color: orange;">{0}</span>'.format(self.get_age()))
        




#user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)