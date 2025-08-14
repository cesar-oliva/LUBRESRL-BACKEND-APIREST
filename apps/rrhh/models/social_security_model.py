from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class SocialSecurity(AbstractAudit):
    class Meta:
        app_label = "rrhh"
        verbose_name = "social security"
        verbose_name_plural = "social securityes"
        ordering = [
            "code",
        ]

    def __str__(self):
        return "{} - {}".format(self.code, self.description)

    code = models.CharField(
        primary_key=True,
        editable=True,
        max_length=6,
        null=False,
        verbose_name="codigo",
    )
    description = models.CharField(
        verbose_name="obra social", max_length=200, blank=False, null=False
    )
    acronym = models.CharField(
        verbose_name="acrónimo",
        max_length=20,
        blank=False,
        null=False,
    )
    phone = models.CharField(
        verbose_name="telefono", max_length=15, blank=True, null=True
    )
    email = models.CharField(
        verbose_name="email",
        max_length=100,
        blank=True,
        null=True,
        default="example@gmail.com",
    )
