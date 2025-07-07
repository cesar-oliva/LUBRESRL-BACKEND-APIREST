from django.db import models
from apps.abstract.models.audit_model import Audit
from .requirement_category_model import RequirementCategory
from .requirement_source_model import RequirementSource


class Requirement(Audit):
    
    class Meta:
        app_label = 'sma'
        verbose_name = "Requirement"
        verbose_name_plural = "Requirements"

    def __str__(self):
        return f"{self.code or '---'} - {self.description[:50]}"

    def is_from_iso(self):
        return self.source.name
        #return self.source and self.source.name == "ISO 45001"
    
    category = models.ForeignKey(RequirementCategory, on_delete=models.SET_NULL, null=True)
    code = models.CharField(max_length=200, blank=True)  
    description = models.TextField()
    source = models.ForeignKey(
        RequirementSource,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="requirements"
    )
    is_mandatory = models.BooleanField(default=True)
