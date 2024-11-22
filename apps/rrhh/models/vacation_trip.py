from django.db import models
from rrhh.models.vacation import Vacation
from abstract.models.audit import Audit


# Create your models here.
class VacationTrip(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacationTrip'
        verbose_name_plural = 'vacationsTrips'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    vacation = models.ForeignKey(Vacation, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=False)
    date_end = models.DateField(blank=False, null=False)
