from django.db import models
from abstract.models.person import Person


# Create your models here.
class Trainer(Person):
    class Meta:
        app_label = 'training'
        verbose_name = 'trainer'
        verbose_name_plural = 'trainers'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    profession= models.CharField(verbose_name='Profesión', max_length=50)
   
    
    