from django.db import models
from apps.abstract.models.document_base_model import AbstractDocument
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from django.core.exceptions import ValidationError


class Document(AbstractDocument):
    
    class Meta:
        app_label = 'sma'
        verbose_name = "Document"
        verbose_name_plural = "Documents"
    
    pdf_file = models.FileField(
        upload_to=MediaPathBuilder(
            base_folder="documents",
            app_name="sma",
            allowed_extensions=["pdf"]
        ),
        null=True,
        blank=True
    )
    
    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith('.pdf'):
            raise ValidationError("El archivo debe tener extensión .pdf")
