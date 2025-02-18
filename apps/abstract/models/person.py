from django.db import models
from datetime import datetime,timedelta
from django.utils.html import format_html
from common.models.gender import Gender
from abstract.models.audit import Audit
from common.models.address import Address

# Create your models here.
class Person(Audit):
    
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'Person'
        verbose_name_plural = 'Peoples'
        ordering = ['dni',]

    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)
    
    dni = models.CharField(max_length=8,blank=True, null=False, verbose_name='dni')
    birth_date = models.DateField() 
    last_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='last name')
    first_name = models.CharField(max_length=90,blank=False, null=False, verbose_name='first name')
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')

     # def get_age(self):
    #     return  datetime.now().year - self.birth_date.year
    
    def get_age(self):
        today = datetime.now()
        age = today.year - self.birth_date.year
        
        # Verificar si ya pasó el cumpleaños este año
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        
        return age
    
    def get_full_name(self):
        return  str(self.last_name)+', '+str(self.first_name)
    
    def set_age(self):
        if self.get_age() > 60:
            return  format_html('<span style="color: yelow;">{0}</span>'.format(self.get_age()))
        else:
            return  format_html('<span style="color: orange;">{0}</span>'.format(self.get_age()))
        
    def get_all_active(self):
        if self.is_Active:
            return  self.objects.all()
        
    @classmethod
    def get_quantity_by_gender(self):
        # Obtener la cantidad de empleados por género
        male_count = self.objects.filter(gender_id=2, is_Active=True).count()
        female_count = self.objects.filter(gender_id=1,is_Active=True).count()
        return female_count
        
