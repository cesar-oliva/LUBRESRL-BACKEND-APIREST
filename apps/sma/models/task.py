from django.db import models
from abstract.models.audit import Audit

# Create your models here.
class Task(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'task'
        verbose_name_plural = 'tasks'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    