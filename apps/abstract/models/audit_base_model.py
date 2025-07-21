from django.db import models

# Create your models here.
class AbstractAudit(models.Model):
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = 'audit'
        verbose_name_plural = 'audits'
    
    creation_date = models.DateTimeField(auto_now_add=True)  # ✅ se setea una sola vez al crear
    updated_date = models.DateTimeField(auto_now=True)       # ✅ se actualiza cada vez que se guarda
    is_active = models.BooleanField(default=True)
    
def delete(self, *args, **kwargs):
        self.is_active = False
        self.save()