from django.db import models
from django.utils import timezone
from django.forms import ValidationError
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice


class IncomeTax(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax"
        verbose_name_plural = "income taxes"

    def __str__(self):
        return f"{self.code_regimen} - {self.get_tax_condition_display()}"

    code_regimen = models.ForeignKey(
        IncomeTaxRegimen,
        on_delete=models.CASCADE,
        to_field="code_regimen",
        related_name="taxes",
        verbose_name="régimen"
    )
    tax_condition = models.IntegerField(
        verbose_name="condición tributaria",
        choices=TaxConditionChoice.choices,
        default=TaxConditionChoice.REGISTERED,
    )
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
    start_date = models.DateField(verbose_name="vigencia desde", default=timezone.now)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        default=timezone.now
    )
    amount_not_subject = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0.00,
        verbose_name="monto no sujeto"
    )

    @property
    def is_active(self):
        from django.utils.timezone import now
        today = now().date()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)
    
    @property
    def is_active(self):
        from django.utils.timezone import now
        today = now().date()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)
    
    @classmethod
    def get_default_tax_rate(cls, code_regimen, tax_condition):
        """
        Retorna la default_tax_rate de acuerdo a code_regimen y tax_condition.
        """
        tax = cls.objects.filter(
            code_regimen=code_regimen,
            tax_condition=tax_condition,
            start_date__lte=models.functions.Now(),
        ).filter(
            models.Q(valid_until__gte=models.functions.Now()) | models.Q(valid_until__isnull=True)
        ).first()
        
        if tax:
            return tax.default_tax_rate
        return None
    
        
    def clean(self):
        if self.tax_condition not in (
            TaxConditionChoice.REGISTERED,
            TaxConditionChoice.NOT_REGISTERED,
        ):
            raise ValidationError("Solo se permiten condiciones tributarias: Inscripto o No Inscripto.")
