from django.db import models
from abstract.models.person import Person
from django.utils.html import format_html
from rrhh.models.social_security import SocialSecurity


# Create your models here.
class Employee(Person):

    class Meta:
        app_label = 'rrhh'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
        ordering = ['cuil',]

    def __str__(self):
        return '{} - {},{}'.format(self.cuil,self.last_name,self.first_name)
    
    cuil = models.CharField(primary_key=True, editable=True, max_length=11,verbose_name='cuil')
    social_security= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE)





