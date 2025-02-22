from django.db import models
from sma.models.riskAssessment import RiskAssessment
from abstract.models.audit import Audit
import uuid
import os

class RiskImage(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'riskAssessment'
        verbose_name_plural = 'risksAssessments'
        ordering = ['id']

    def renameImageWithGuid(instance, filename):
        ext = filename.split('.')[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join('images/sma', unique_name)

    def __str__(self):
        return f"{self.id}"

    riskAssessment = models.ForeignKey(RiskAssessment, related_name='images', on_delete=models.CASCADE)
    riskImage = models.ImageField(upload_to=renameImageWithGuid,verbose_name='Evidencia',blank=True)
                
    def get_filename(self):
        return os.path.basename(self.riskImage.name)

    get_filename.short_description = 'image' # Esto le pone un nombre más legible en el admin