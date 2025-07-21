from django.db import models
from apps.abstract.models.requirement_base_model import AbstractRequirement
from .requirement_category_model import RequirementCategory
from .requirement_source_model import RequirementSource


class Requirement(AbstractRequirement):
    
    class Meta:
        app_label = 'enterprise'
        verbose_name = "Requirement"
        verbose_name_plural = "Requirements"
    
    category = models.ForeignKey(RequirementCategory, on_delete=models.SET_NULL, null=True)
    source = models.ForeignKey(
        RequirementSource,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="requirements"
    )

