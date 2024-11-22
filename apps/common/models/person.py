from django.db import models
from common.models.gender import Gender
from rrhh.models.social_security import SocialSecurity

# Create your models here.
class Person(models.Model):
    class Meta:
        abstract = True
        app_label = 'common'
        verbose_name = 'Person'
        verbose_name_plural = 'Peoples'
        ordering = ['dni',]

    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)
    
    dni = models.CharField(max_length=8,blank=True, null=False, verbose_name='dni')
    birth_date = models.DateField() 
    first_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='first name')
    last_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='last name')
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    social_security= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')
