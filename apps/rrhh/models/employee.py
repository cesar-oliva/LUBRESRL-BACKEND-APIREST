from django.db import models
from django.utils.safestring import mark_safe
import os
from abstract.models.person import Person
from django.utils.html import format_html


# Create your models here.
class Employee(Person):

    class Meta:
        app_label = 'rrhh'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
        ordering = ['cuil',]

    def __str__(self):
        return '{}, {}'.format(self.last_name,self.first_name)
    
    cuil = models.CharField(primary_key=True, editable=True, max_length=11,verbose_name='cuil')
   
    @property
    def image_preview(self):
        baseUrl = os.getenv("BASE_URL") 
        if self.image:
            return mark_safe(f'<img src="{baseUrl}{self.image.url}" width="50" height="50" />')
        return "No Image"  





