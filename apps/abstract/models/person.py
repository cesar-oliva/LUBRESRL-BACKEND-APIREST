from django.db import models
from datetime import datetime,timedelta
from django.utils.html import format_html
from common.models.gender import Gender
from abstract.models.audit import Audit
from common.models.address import Address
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

    def renameImageWithGuid(instance, filename):
        ext = filename.split('.')[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join('images/rrhh', unique_name)

    def __str__(self):
        return '{}, {}'.format(self.lastName, self.firstName)
    
    dni = models.CharField(max_length=8,blank=True, null=False, verbose_name='dni')
    employeeImage = models.ImageField(upload_to=renameImageWithGuid,verbose_name='Foto',blank=True)
    birthDate = models.DateField() 
    lastName = models.CharField(max_length=90,blank=False, null=False, verbose_name='last name')
    firstName = models.CharField(max_length=90,blank=False, null=False, verbose_name='first name')
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10,blank=True, null=True, verbose_name='phone')
    email = models.CharField(max_length=100,blank=True, null=True, verbose_name='email',default='example@gmail.com')

     # def get_age(self):
    #     return  datetime.now().year - self.birth_date.year
    
    def getAge(self):
        today = datetime.now()
        age = today.year - self.birth_date.year
        
        # Verificar si ya pasó el cumpleaños este año
        if (today.month, today.day) < (self.birthDate.month, self.birthDate.day):
            age -= 1
        
        return age
    
    def getFullName(self):
        return  str(self.lastName)+', '+str(self.firstName)
    
    def setAge(self):
        if self.getAge() > 60:
            return  format_html('<span style="color: yelow;">{0}</span>'.format(self.getAge()))
        else:
            return  format_html('<span style="color: orange;">{0}</span>'.format(self.getAge()))
        
    def getAllActive(self):
        if self.isActive:
            return  self.objects.all()
        
    @classmethod
    def getQuantityByGender(self):
        # Obtener la cantidad de empleados por género
        maleCount = self.objects.filter(gender_id=2, isActive=True).count()
        femaleCount = self.objects.filter(gender_id=1,isActive=True).count()
        return femaleCount
        
