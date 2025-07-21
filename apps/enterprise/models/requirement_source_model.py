from django.db import models
from apps.abstract.models.requirement_base_model import AbstractRequirementSource
from apps.common.models.authority_model import Authority
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from django.core.exceptions import ValidationError


class RequirementSource(AbstractRequirementSource):

    class Meta:
        app_label = 'enterprise'
        verbose_name = "Requirement Source"
        verbose_name_plural = "Requirement Sources"
    
    authority = models.ForeignKey(Authority, on_delete=models.CASCADE, null=True, related_name='enterprise_sources')
    pdf_file = models.FileField(verbose_name='fuente',
                            upload_to=MediaPathBuilder(
                            base_folder="documents",
                            app_name="enterprise",
                            allowed_extensions=["pdf"]
                        ),null=True,blank=True)

    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith('.pdf'):
            raise ValidationError("El archivo debe tener extensión .pdf")