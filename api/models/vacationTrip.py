from django.db import models
from api.models.vacation import Vacation


# Create your models here.
class VacationTrip(models.Model):
    class Meta:
        app_label = 'api'
        verbose_name = 'vacationTrip'
        verbose_name_plural = 'vacationsTrips'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    vacation = models.ForeignKey(Vacation, on_delete=models.CASCADE)
    date_start = models.DateField()
    date_end = models.DateField()
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)