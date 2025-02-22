from django.db import models
from abstract.models.audit import Audit


# Create your models here.
class SocialSecurity(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'socialSecurity'
        verbose_name_plural = 'socialSecurityes'
        ordering = ['code',]

    def __str__(self):
        return '{} - {}'.format(self.code,self.description)
    
    code = models.CharField(primary_key=True, editable=True, max_length=6, null=False, verbose_name='code')
    description = models.CharField(max_length=200,blank=False, null=False, verbose_name='socialSecurity')
    acronym = models.CharField(max_length=20,blank=False, null=False, verbose_name='acronym')
    phone = models.CharField(max_length=15,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')


