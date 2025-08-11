from django.db import models
from apps.common.abstracts.equipment_base_abstract import AbstractEquipment
from apps.sma.enums.extinguisher_choice_enum import FireExtinguisherChoice
from datetime import date

HYDRAULIC_VALID_YEARS = 1  # Puedes cambiar este valor según la norma


class FireExtinguisher(AbstractEquipment):

    def __str__(self):
        return f"{self.kind} - {self.serial_number} at {self.location}"

    class Meta:
        ordering = ["serial_number"]

    kind = models.CharField(verbose_name="clase", max_length=20)
    serial_number = models.CharField(verbose_name="serie", max_length=50)
    weight_kg = models.DecimalField(
        verbose_name="Kg", max_digits=5, decimal_places=2
    )
    brand = models.CharField(verbose_name="marca", max_length=50)
    iso_code = models.CharField(verbose_name="iso", max_length=20)
    location = models.CharField(verbose_name="ubicación", max_length=100)
    hydraulic_test_year = models.PositiveIntegerField(
        verbose_name="P.H.", null=True, blank=True
    )

    @property
    def latest_inspection(self):
        return self.fireextinguisher_evidence.order_by(
            "-expiration_date"
        ).first()

    @property
    def status(self):
        if not self.is_active:
            return FireExtinguisherChoice.OUT_OF_SERVICE

        current_year = date.today().year

        if self.hydraulic_test_year:
            years_since_test = current_year - self.hydraulic_test_year

            if years_since_test > HYDRAULIC_VALID_YEARS:
                return FireExtinguisherChoice.EXPIRED
            elif years_since_test == HYDRAULIC_VALID_YEARS:
                return FireExtinguisherChoice.TO_UPDATE

        inspection = self.latest_inspection
        if inspection and inspection.expiration_date:
            days_to_expire = (inspection.expiration_date - date.today()).days
            if days_to_expire < 0:
                return FireExtinguisherChoice.EXPIRED
            elif days_to_expire <= 15:
                return FireExtinguisherChoice.TO_UPDATE
            else:
                return FireExtinguisherChoice.VALID

        return FireExtinguisherChoice.VALID
