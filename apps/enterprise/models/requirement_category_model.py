from django.db import models
from apps.abstract.models.requirement_base_model import AbstractRequirementCategory


class RequirementCategory(AbstractRequirementCategory):
  
    class Meta:
        app_label = 'enterprise'
        verbose_name = "Requirement Category"
        verbose_name_plural = "Requirement Categories"