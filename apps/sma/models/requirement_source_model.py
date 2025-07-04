from django.db import models
from apps.abstract.models.audit_model import Audit
from apps.sma.models.authority_model import Authority
from apps.sma.utils.file_upload import rename_pdf_with_guid
from django.core.exceptions import ValidationError


class RequirementSource(Audit):

    class Meta:
        app_label = 'sma'
        verbose_name = "Requirement Source"
        verbose_name_plural = "Requirement Sources"

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=100, unique=True)  
    description = models.TextField(blank=True)
    authority = models.ForeignKey(Authority, on_delete=models.CASCADE, null=True, related_name='sources')
    pdf_file = models.FileField(upload_to=rename_pdf_with_guid, null=True, blank=True)

    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith('.pdf'):
            raise ValidationError("El archivo debe tener extensión .pdf")