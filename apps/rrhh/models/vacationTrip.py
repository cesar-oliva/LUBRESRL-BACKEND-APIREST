from django.db import models
from abstract.models.audit import Audit
from rrhh.models.vacationSummary import VacationSummary 
from django.core.exceptions import ValidationError

# Create your models here.
class VacationTrip(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacation_trip'
        verbose_name_plural = 'vacations_trips'
        ordering = ['id',]

    def __str__(self):
        return '{} - {}'.format(self.start_date.strftime("%d/%m/%y"), self.end_date.strftime("%d/%m/%y"))
       
    STATE_CHOICE = [
        ('A', 'Approved'), 
        ('P', 'Pending'), 
        ('C', 'Canceled')
        ]
        
    vacation_summary = models.ForeignKey(VacationSummary,on_delete=models.SET_NULL,null=True,blank=True,related_name='trips',verbose_name='Resumen de Vacaciones')
    start_date = models.DateField(verbose_name='inicio', blank=False, null=False)
    end_date = models.DateField(verbose_name='fin', blank=False, null=False)
    state =  models.CharField(verbose_name='estado', max_length=1, choices=STATE_CHOICE, default='P', blank=True, null=False)
    
    def clean(self):
        if self.start_date and self.end_date and self.start_date > self.end_date:
            raise ValidationError("La fecha de inicio no puede ser posterior a la fecha de fin.")

