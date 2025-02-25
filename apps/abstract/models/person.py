from django.db import models
from datetime import datetime
from django.utils.html import format_html
from common.models.gender import Gender
from abstract.models.audit import Audit
import uuid
import os

# Create your models here.
class Person(Audit):
    
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'Person'
        verbose_name_plural = 'Peoples'
        ordering = ['dni',]

    def rename_image_with_guid(instance, file_name):
        ext = file_name.split('.')[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join('images/rrhh', unique_name)

    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)
    
    dni = models.CharField(verbose_name='dni', max_length=8,blank=True, null=False)
    employee_image = models.ImageField(verbose_name='foto',upload_to=rename_image_with_guid,blank=True)
    birth_date = models.DateField(verbose_name='fecha cumpleaños') 
    last_name = models.CharField(verbose_name='apellidos',max_length=90,blank=False, null=False)
    first_name = models.CharField(verbose_name='nombres',max_length=90,blank=False, null=False)
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE,verbose_name='genero')
    phone = models.CharField(verbose_name='telefono',max_length=10,blank=True, null=True)
    email = models.CharField(verbose_name='email',max_length=100,blank=True, null=True,default='example@gmail.com')
    
    def get_age(self):
        today = datetime.now()
        age = today.year - self.birth_date.year
        
        # Verificar si ya pasó el cumpleaños este año
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        
        return age
    
    def get_full_name(self):
        return  str(self.last_name)+', '+str(self.first_name)

    def get_all_active(self):
        if self.is_Active:
            return  self.objects.all()
        
    @classmethod
    def get_quantity_by_gender(self):
        # Obtener la cantidad de empleados por género
        male_count = self.objects.filter(gender_id=2, is_Active=True).count()
        female_count = self.objects.filter(gender_id=1,is_Active=True).count()
        return female_count
        
    def set_age(self):
        if self.get_age() >= 60:
            return  format_html('<span style="color: red;">{0}</span>'.format(self.get_age()))
        elif self.get_age() < 30:
            return format_html('<span style="color: green;">{0}</span>'.format(self.get_age()))
        else:
            return  format_html('<span style="color: orange;">{0}</span>'.format(self.get_age())) 