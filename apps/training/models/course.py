from django.db import models
from abstract.models.audit import Audit


# Create your models here.
class Course(Audit):
    class Meta:
        app_label = 'training'
        verbose_name = 'course'
        verbose_name_plural = 'courses'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    title = models.CharField(max_length=80,blank=True, null=False, verbose_name='title')
    content = models.TextField()
    duration = models.TimeField()
    date_start = models.DateField(blank=False, null=True)
    date_end = models.DateField(blank=True, null=True)
   
    
    