from django.db import models

class SupplierFile(models.Model):
    file = models.FileField(upload_to='documents/supply/%Y-%m')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    processing_log = models.TextField(blank=True)

    def __str__(self):
        return f"({'OK' if self.processed else 'PENDING'})"