from datetime import timedelta
from django.db import models
from rrhh.models.contract import Contract
from abstract.models.audit import Audit


# Create your models here.
class VacationTrip(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacation_trip'
        verbose_name_plural = 'vacations_trips'
        ordering = ['id',]

    def __str__(self):
        return '{} - {}'.format(self.start_date.strftime("%d/%m/%y"), self.end_date.strftime("%d/%m/%y"))
    
    @property
    def number_of_days_requested(self):
        return (self.end_date - self.start_date).days + 1
    
    @property
    def working_days(self):
        days = 0
        for n in range(self.number_of_days_requested):
            if (self.start_date + timedelta(n)).weekday() < 5:
                days += 1
        return days
    
    STATE_CHOICE = [
        ('A', 'Approved'), 
        ('P', 'Pending'), 
        ('C', 'Canceled')
        ]
        
    period = models.CharField(verbose_name='Periodo', max_length=4,blank=True, null=False)
    contract= models.ForeignKey(Contract, on_delete=models.CASCADE)
    start_date = models.DateField(verbose_name='inicio', blank=False, null=False)
    end_date = models.DateField(verbose_name='fin', blank=False, null=False)
    state =  models.CharField(verbose_name='estado', max_length=1, choices=STATE_CHOICE, default='P', blank=True, null=False)

    