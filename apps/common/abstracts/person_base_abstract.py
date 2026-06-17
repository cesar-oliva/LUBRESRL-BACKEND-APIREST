from django.db import models
from apps.common.models.gender_model import Gender
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.common.services.person_service import PersonService
from apps.common.utils.media_path_builder_util import MediaPathBuilder


# Create your models here.
class AbstractPerson(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "person"
        verbose_name_plural = "peoples"
        ordering = [
            "dni",
        ]

    def __str__(self):
        return "{}, {}".format(self.last_name, self.first_name)

    dni = models.CharField(
        verbose_name="dni", max_length=8, blank=True, null=False
    )
    image = models.ImageField(
        verbose_name="foto",
        upload_to=MediaPathBuilder(
            base_folder="images",
            app_name="rrhh",
            folder_name="contracts",
            allowed_extensions=["jpg", "png"],
        ),
        blank=True,
    )
    birth_date = models.DateField(verbose_name="nacimiento")
    last_name = models.CharField(
        verbose_name="apellidos", max_length=90, blank=False, null=False
    )
    first_name = models.CharField(
        verbose_name="nombres", max_length=90, blank=False, null=False
    )
    gender = models.ForeignKey(
        Gender, on_delete=models.CASCADE, verbose_name="genero"
    )
    phone = models.CharField(
        verbose_name="telefono", max_length=10, blank=True, null=True
    )
    email = models.CharField(
        verbose_name="email",
        max_length=100,
        blank=True,
        null=True,
        default="example@gmail.com",
    )

    def get_age(self):
        return PersonService.calculate_age(self.birth_date)

    def set_age(self):
        return PersonService.format_age_colored(self.get_age())

    def get_full_name(self):
        return str(self.last_name) + ", " + str(self.first_name)
