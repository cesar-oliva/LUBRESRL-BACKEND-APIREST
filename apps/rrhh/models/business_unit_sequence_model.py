from django.db import models
from django.core.exceptions import ValidationError

from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class BusinessUnitSequence(AbstractAudit):
    """
    Configuración de secuencia de legajos.

    Responsabilidad:
        - Definir rango permitido
        - Mantener correlativo actual
        - Validar integridad de secuencias
    """

    class Meta:
        app_label = "rrhh"
        verbose_name = "business unit sequence"
        verbose_name_plural = "business unit sequences"

    business_unit = models.OneToOneField(
        BusinessUnit,
        on_delete=models.CASCADE,
        related_name="sequence_config",
    )

    start_number = models.PositiveIntegerField(
        verbose_name="inicio"
    )

    end_number = models.PositiveIntegerField(
        verbose_name="fin",
        blank=True,
        null=True,
    )

    current_number = models.PositiveIntegerField(
        verbose_name="actual",
        default=0,
    )

    def __str__(self):
        return (
            f"{self.business_unit} "
            f"[{self.start_number}-{self.end_number}]"
        )

    def clean(self):
        """
        Valida integridad de rangos.

        Reglas:
            - inicio < fin
            - current dentro del rango
            - no superposición entre unidades
        """

        self._validate_range_order()
        self._validate_current_number()
        self._validate_overlap()

    def _validate_range_order(self):
        """
        Valida que inicio sea menor a fin.
        """

        if (
            self.end_number is not None
            and self.start_number >= self.end_number
        ):
            raise ValidationError({
                "end_number": (
                    "El número final debe ser mayor al inicial."
                )
            })

    def _validate_current_number(self):
        """
        Valida que current_number
        permanezca dentro del rango.
        """

        if self.current_number == 0:
            return

        if self.current_number < self.start_number:
            raise ValidationError({
                "current_number": (
                    "El correlativo actual no puede "
                    "ser menor al inicio."
                )
            })

        if (
            self.end_number is not None
            and self.current_number > self.end_number
        ):
            raise ValidationError({
                "current_number": (
                    "El correlativo actual supera "
                    "el rango permitido."
                )
            })

    def _validate_overlap(self):
        """
        Evita superposición de rangos
        entre unidades de negocio.
        """

        sequences = (
            BusinessUnitSequence.objects
            .exclude(pk=self.pk)
        )

        for sequence in sequences:

            # rango abierto (sin fin)
            other_end = sequence.end_number or 999999999
            current_end = self.end_number or 999999999

            overlap = (
                self.start_number <= other_end
                and current_end >= sequence.start_number
            )

            if overlap:
                raise ValidationError(
                    (
                        f"El rango se superpone con "
                        f"{sequence.business_unit}"
                    )
                )
                
                
    def save(self, *args, **kwargs):

        self.full_clean()

        super().save(*args, **kwargs)