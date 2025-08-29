from unicodedata import category
from django.db import models
from apps.common.models.state_model import State
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.models.centroid_model import Centroid
from apps.common.enums.city_category_choice_enum import CityCategoryChoice


# Create your models here.
class City(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "city"
        verbose_name_plural = "cities"
        ordering = ["name"]

    def __str__(self):
        return self.name

    state = models.ForeignKey(
        State,
        on_delete=models.CASCADE,
        verbose_name="provincia",
        blank=True,
        null=True,
    )
    name = models.CharField(
        verbose_name="nombre", max_length=40, blank=True, null=True
    )
    full_name = models.CharField(
        verbose_name="nombre completo", max_length=100, blank=True, null=True
    )
    category = models.CharField(
        max_length=2,
        choices=CityCategoryChoice.choices,
        default=CityCategoryChoice.DEPARTMENT,
        verbose_name="categoria",
        blank=True
    )
    centroid = models.ForeignKey(
        Centroid,
        on_delete=models.CASCADE,
        verbose_name="coordenadas",
        blank=True,
        null=True,
    )