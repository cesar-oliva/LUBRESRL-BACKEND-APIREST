from datetime import timedelta
from django.db import models
from rrhh.models.contract import Contract
from abstract.models.audit import Audit


# Create your models here.
class VacationTrip(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacationTrip'
        verbose_name_plural = 'vacationsTrips'
        ordering = ['id',]

    def __str__(self):
        return '{} - {}'.format(self.date_start.strftime("%d/%m/%y"), self.date_end.strftime("%d/%m/%y"))
    
    @property
    def number_of_days_requested(self):
        return (self.date_end - self.date_start).days + 1
    
    @property
    def working_days(self):
        days = 0
        for n in range(self.number_of_days_requested):
            if (self.date_start + timedelta(n)).weekday() < 5:
                days += 1
        return days
    
    vacation_state = [('A', 'Approved'), ('P', 'Pending'), ('C', 'Canceled')]
        
    period = models.CharField(verbose_name='año', max_length=4,blank=True, null=False)
    contract= models.ForeignKey(Contract, on_delete=models.CASCADE)
    date_application = models.DateField(verbose_name='fecha_solicitud', blank=False, null=False)
    date_start = models.DateField(verbose_name='fecha_inicio', blank=False, null=False)
    date_end = models.DateField(verbose_name='fecha_fin', blank=False, null=False)
    state =  models.CharField(verbose_name='estado', max_length=1, choices=vacation_state, default='P', blank=True, null=False)
