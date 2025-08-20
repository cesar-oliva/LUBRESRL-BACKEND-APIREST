from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class AbsenceType(AbstractAudit):

    class Meta:
        app_label = "rrhh"
        verbose_name = "absence type"
        verbose_name_plural = "absence types"

    def __str__(self):
        return self.name

    name = models.CharField(max_length=50, verbose_name="nombre")
    description = models.CharField(max_length=255, blank=True, verbose_name="descripción")
    requires_justification = models.BooleanField(default=True,verbose_name="requiere justificación")
    legal_mandated = models.BooleanField(default=False, verbose_name="legalmente obligatorio")
    paid = models.BooleanField(default=False, verbose_name="remunerado")  
    requires_approval = models.BooleanField(default=False, verbose_name="requiere aprobación")
    deducts_from_vacation = models.BooleanField(default=False, verbose_name="descuenta vacaciones")
    affects_attendance_bonus = models.BooleanField(default=False, verbose_name="afecta presentismo")
    affects_bonus = models.BooleanField(default=False, verbose_name="afecta bonificación")
