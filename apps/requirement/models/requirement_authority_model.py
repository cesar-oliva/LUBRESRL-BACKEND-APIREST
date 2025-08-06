from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.requirement.enums.jurisdiction_choice_enum import JurisdictionChoice


class RequirementAuthority(AbstractAudit):

    class Meta:
        app_label = "requirement"
        verbose_name = "requirement authority"
        verbose_name_plural = "requirement authorities"

    def __str__(self):
        return f"{self.acronym or ''} - {self.name}".strip(" -")

    acronym = models.CharField(max_length=50, verbose_name="acronimo")
    name = models.CharField(max_length=255, unique=True, verbose_name="nombre")
    jurisdiction = models.CharField(
        max_length=2,
        choices=JurisdictionChoice.choices,
        default=JurisdictionChoice.NATIONAL,
        verbose_name="jurisdicción",
    )
    description = models.TextField(verbose_name="descripción")
    website = models.URLField(verbose_name="sitio web")
