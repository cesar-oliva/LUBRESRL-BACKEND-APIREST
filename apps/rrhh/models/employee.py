from django.db import models
from apps.abstract.models.person import Person
from apps.rrhh.utils.image_helpers import get_image_preview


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
    def get_image_preview(self):
        return get_image_preview(self.image)
    




