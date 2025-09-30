from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.town_model import Town
from apps.common.enums.street_type_choice_enum import StreetTypeChoice


class Address(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "address"
        verbose_name_plural = "addresses"
        ordering = ["id"]

    def __str__(self):
        parts = [
            f"{self.street_type or ''} {self.street or ''}".strip(),
            self.number or "",
            f"({self.additional_reference})" if self.additional_reference else "",
        ]
        return " ".join([p for p in parts if p])

    # 🔹 Relación
    town = models.ForeignKey(
        Town, on_delete=models.CASCADE, blank=True, null=True
    )

    # 🔹 Datos de calle    
    street_type = models.CharField(
        verbose_name="tipo de calle",
        max_length=2,
        choices=StreetTypeChoice.choices,
        default=StreetTypeChoice.STREET,
    )

    street = models.CharField(
        verbose_name="nombre de calle",
        max_length=100,
        blank=True,
        null=False,
    )
    number = models.CharField(
        verbose_name="número",
        max_length=10,
        blank=True,
        null=True,
    )
    floor = models.CharField(          # Piso (ej: "PB", "3", "10A")
        verbose_name="piso",
        max_length=10,
        blank=True,
        null=True,
    )
    apartment = models.CharField(      # Departamento dentro del piso
        verbose_name="departamento",
        max_length=10,
        blank=True,
        null=True,
    )
    # 🔹 Extras
    intersection = models.CharField(
        verbose_name="intersección",
        max_length=150,
        blank=True,
        null=True,
    )
    neighborhood = models.CharField(
        verbose_name="barrio",
        max_length=100,
        blank=True,
        null=True,
    )
    
    # 🔹 Datos complementarios de vivienda
    block = models.CharField(          # Manzana o bloque en barrios
        verbose_name="manzana / bloque",
        max_length=20,
        blank=True,
        null=True,
    )
    lot = models.CharField(            # Lote dentro de la manzana
        verbose_name="lote",
        max_length=20,
        blank=True,
        null=True,
    )
    house = models.CharField(          # Número de casa (si aplica)
        verbose_name="casa",
        max_length=20,
        blank=True,
        null=True,
    )
    
    additional_reference = models.CharField(
        verbose_name="referencia adicional",
        max_length=150,
        blank=True,
        null=True,
    )
    raw_address = models.CharField(
        verbose_name="dirección original",
        max_length=255,
        blank=True,
        null=True,
        help_text="Texto completo como fue ingresado",
    )

    def save(self, *args, **kwargs):
        """Arma la dirección completa en raw_address antes de guardar"""
        fields = [
            (self.get_street_type_display() if self.street_type else "", "{}"),
            (self.street, "{}"),
            (self.number, "N° {}"),
            (self.floor, "Piso {}"),
            (self.apartment, "Dpto {}"),
            (self.block, "Manzana {}"),
            (self.lot, "Lote {}"),
            (self.house, "Casa {}"),
            (self.neighborhood, "Barrio {}"),
            (self.intersection, "Esq. {}"),
            (str(self.town) if self.town else "", "{}"),
            (self.additional_reference, "Ref: {}"),
        ]

        # Construcción en una sola línea
        self.raw_address = ", ".join(fmt.format(val) for val, fmt in fields if val)

        super().save(*args, **kwargs)