from django.db import models
from datetime import datetime,timedelta
from django.utils.html import format_html
from abstract.models.person import Person
from rrhh.models.social_security import SocialSecurity


# Create your models here.
class Employee(Person):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
        ordering = ['cuil',]

    def __str__(self):
        cadena = (self.cuil)
        return cadena
    
    cuil = models.CharField(editable=True, max_length=11, verbose_name='cuil')
    social_security= models.ForeignKey(SocialSecurity, on_delete=models.CASCADE)
    
    def get_age(self):
        return  datetime.now().year - self.birth_date.year
    
    def set_age(self):
        if self.get_age() > 60:
            return  format_html('<span style="color: yelow;">{0}</span>'.format(self.get_age()))
        else:
            return  format_html('<span style="color: orange;">{0}</span>'.format(self.get_age()))
        
    def get_all_active(self):
        if self.is_Active:
            return  self.objects.all()
    
    def get_quantity_by_gender(self):
        if self.is_Active:
            return  {male: self.objects.filter(gender="Male").count(),female: self.objects.filter(gender="Female").count()}
        


#user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)