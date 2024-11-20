from django.db import models
from rrhh.models.models_vacation import Vacation


# Create your models here.
class VacationTrip(models.Model):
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
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)