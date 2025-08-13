from django.db import models
from django.db.models import CharField, TextField


# Create your models here.
class AbstractAudit(models.Model):
    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "audit"
        verbose_name_plural = "audits"

    creation_date = models.DateTimeField(
        auto_now_add=True
    )  # ✅ se setea una sola vez al crear
    updated_date = models.DateTimeField(
        auto_now=True
    )  # ✅ se actualiza cada vez que se guarda
    is_active = models.BooleanField(default=True)


    def delete(self, *args, **kwargs):
        self.is_active = False
        self.save()

    def save(self, *args, **kwargs):
            for field in self._meta.fields:
                if isinstance(field, (CharField, TextField)):
                    if field.name != 'encrypted_password':
                        val = getattr(self, field.name, None)
                        if isinstance(val, str) and val:
                            setattr(self, field.name, val.lower())
            super().save(*args, **kwargs)
