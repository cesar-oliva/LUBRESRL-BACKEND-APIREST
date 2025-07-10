from apps.abstract.models.company_model import Company


class Supplier(Company):
    class Meta:
        app_label = 'enterprise'
        verbose_name = "supplier"
        verbose_name_plural = "suppliers"
        ordering = ['name',]

    def __str__(self):
        return f"{self.name}"


    
            