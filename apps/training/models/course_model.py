from django.db import models
from apps.abstract.models.audit_model import Audit
from apps.training.models.trainer_model import Trainer
from django.core.exceptions import ValidationError


# Create your models here.
class Course(Audit):
    class Meta:
        app_label = 'training'
        verbose_name = 'course'
        verbose_name_plural = 'courses'
        ordering = ['id',]

    def __str__(self):
        return f"{self.title}"
    
    title = models.CharField(verbose_name='titulo', max_length=100,blank=True, null=False)
    content = models.TextField(verbose_name='contenido', max_length=750,blank=True, null=False)
    
