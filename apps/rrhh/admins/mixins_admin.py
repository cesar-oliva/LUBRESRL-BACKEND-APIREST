from django.utils.html import format_html
from datetime import datetime, date
from apps.common.utils.image_preview_builder_util import ImagePreviewBuilder


# ========== Mixins reutilizables por campo ==========
class ImagePreviewMixin:
    def image_preview(self, obj):
        image = None
        if hasattr(obj, "image"):
            image = obj.image
        elif hasattr(obj, "employee") and hasattr(obj.employee, "image"):
            image = obj.employee.image

        preview = ImagePreviewBuilder(
            width=80, height=80, alt_text="Foto de empleado"
        )
        return preview(image)

    image_preview.short_description = "Foto"


class AgeMixin:
    def age(self, obj):
        return obj.set_age()

    age.short_description = "Edad"


class FullNameMixin:
    def full_name(self, obj):
        return obj.get_full_name()

    full_name.short_description = "Nombre completo"


class ColoredAgeDisplayMixin:
    def colored_age(self, obj):
        age = self._calculate_age(obj.birth_date)
        if age >= 60:
            color = "red"
        elif age < 30:
            color = "green"
        else:
            color = "orange"
        return format_html('<span style="color: {};">{}</span>', color, age)

    colored_age.short_description = "Edad (Color)"

    def _calculate_age(self, birth_date):
        today = date.today()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age


class FormattedBirthDateMixin:
    def birthday(self, obj):
        return obj.birth_date.strftime("%d/%m/%Y")

    birthday.short_description = "Nacimiento"


class CuilMixin:
    def cuil(self, obj):
        return obj.employee.cuil

    cuil.short_description = "Cuil"


class NumberFileMixin:
    def number_file(self, obj):
        return obj.get_number_file

    number_file.short_description = "Legajo"


class AntiqueMixin:
    def antique(self, obj):
        return obj.get_antique

    antique.short_description = "Antigüedad"


# ========== Mixins compuestos por tipo de admin ==========


class PersonAdminMixin(
    ImagePreviewMixin,
    FullNameMixin,
    AgeMixin,
    FormattedBirthDateMixin,
):
    """Para modelos como Employee, basados en Person."""


class ContractAdminMixin(
    ImagePreviewMixin,
    FullNameMixin,
    ColoredAgeDisplayMixin,
    NumberFileMixin,
    CuilMixin,
    AntiqueMixin,
):
    """Para el modelo Contract que requiere múltiples campos relacionados."""
