from django.db import models
from abstract.models.audit import Audit
from training.models.trainer import Trainer
from django.core.exceptions import ValidationError


# Create your models here.
class Course(Audit):
    class Meta:
        app_label = 'training'
        verbose_name = 'course'
        verbose_name_plural = 'courses'
        ordering = ['id',]

    def __str__(self):
        return f"{self.title} ({self.id})"
    
    title = models.CharField(verbose_name='titulo', max_length=80,blank=True, null=False)
    content = models.TextField(verbose_name='contenido', max_length=80,blank=True, null=False)
    duration = models.DurationField(verbose_name="duración")
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE,null=True, blank=True, verbose_name='entrenador')
    start_date = models.DateField(blank=False, null=False)
    end_date = models.DateField(blank=True, null=False)
   
    def clean(self):
        self.validate_dates()
    
    def validate_dates(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError("La fecha de finalización no puede ser antes de la fecha de inicio.")
        
        