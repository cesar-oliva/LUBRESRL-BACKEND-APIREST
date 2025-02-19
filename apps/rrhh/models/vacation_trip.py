from datetime import timedelta, date
from datetime import datetime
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
        """
        Calcula los días laborales (lunes a viernes) trabajados desde la fecha de inicio del contrato
        hasta la fecha de inicio de las vacaciones.
        """
        contract_start = self.contract.date_start

        # Aseguramos que ambas fechas sean tipo `date`
        if isinstance(contract_start, datetime):  # Si `contract_start` es un datetime
            contract_start = contract_start.date()  # Convertimos a solo fecha

        date_start = self.date_start  # `date_start` ya es un objeto `date`

        # Calculamos el rango de días entre la fecha de inicio del contrato y la fecha de inicio de las vacaciones
        days = 0
        for n in range((date_start - contract_start).days + 1):  # Incluye la fecha de inicio de las vacaciones
            current_day = contract_start + timedelta(days=n)
            if current_day.weekday() < 5:  # Lunes a Viernes
                days += 1
        return days
    
    @property
    def vacation_days(self):
        """
        Calcula los días de vacaciones teniendo en cuenta la antigüedad hasta el 31 de diciembre 
        del año anterior a la fecha de la consulta.
        """
        contract = self.contract

        # Tomamos la fecha de la consulta (puede ser el día actual)
        current_date = datetime.now().date()

        # Calculamos el 31 de diciembre del año anterior
        end_of_previous_year = datetime(current_date.year - 1, 12, 31).date()

        # Calculamos la antigüedad hasta el 31 de diciembre del año anterior
        antiguedad = end_of_previous_year.year - contract.date_start.year

        # Si el empleado no ha llegado a su primer aniversario, la antigüedad es 0
        if end_of_previous_year < contract.date_start:
            antiguedad = 0

        # Calcular los días de vacaciones según la antigüedad
        if antiguedad <= 5:
            vacaciones = 14
        elif antiguedad <= 10:
            vacaciones = 21
        elif antiguedad <= 20:
            vacaciones = 28
        else:
            vacaciones = 35

        # Verificar si el empleado tiene derecho a las vacaciones completas
        if self.working_days >= 183:  # Años laborados >= 6 meses (días hábiles en un año)
            return vacaciones
        else:
            # Si no ha trabajado la mitad del año, se calcula proporcionalmente
            vacaciones_proporcionales = (self.working_days / 20)
            return round(vacaciones_proporcionales)

    
    @property
    def remaining_vacation_days(self):
        """
        Devuelve los días restantes de vacaciones, calculando la diferencia entre los días de vacaciones
        totales y los días ya solicitados.
        """
        total_vacation_days = self.vacation_days
        days_requested = self.number_of_days_requested
        remaining_days = total_vacation_days - days_requested

        return remaining_days if remaining_days >= 0 else 0  # No puede haber días negativos
    
    vacation_state = [('A', 'Approved'), ('P', 'Pending'), ('C', 'Canceled')]
        
    period = models.CharField(verbose_name='Periodo', max_length=4,blank=True, null=False)
    contract= models.ForeignKey(Contract, on_delete=models.CASCADE)
    date_start = models.DateField(verbose_name='fecha_inicio', blank=False, null=False)
    date_end = models.DateField(verbose_name='fecha_fin', blank=False, null=False)
    state =  models.CharField(verbose_name='estado', max_length=1, choices=vacation_state, default='P', blank=True, null=False)
