from django.db import models
from abstract.models.audit import Audit
from common.models.town import Town



# Create your models here.
class Address(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'address'
        verbose_name_plural = 'addresses'
        ordering = ['id',]

    def __str__(self):
        return '{} {} ({})'.format(self.street,self.number,self.additional_reference)
    
    town = models.ForeignKey(Town, on_delete=models.CASCADE, blank=True, null=True)
    street = models.CharField(verbose_name='calle',max_length=50,blank=True, null=False)
    number = models.CharField(verbose_name='número', max_length=10, blank=True, null=True)
    additional_reference = models.CharField(verbose_name='referencia_adicional', max_length=100, blank=True, null=True)