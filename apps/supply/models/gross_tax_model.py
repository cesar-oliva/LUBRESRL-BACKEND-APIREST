from django.db import models
from .tax_model import Tax
from .supplier_model import Supplier


class GrossTax(Tax):
    class Meta:
        app_label = "supply"
        verbose_name = "gross tax"
        verbose_name_plural = "gross taxes"
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.supplier} - {self.default_tax_rate} desde {self.start_date}"

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="Proveedor")
