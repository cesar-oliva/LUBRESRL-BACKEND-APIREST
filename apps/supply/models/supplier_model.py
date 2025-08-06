from apps.common.abstracts.company_base_abstract import AbstractCompany


class Supplier(AbstractCompany):
    class Meta:
        app_label = "supply"
        verbose_name = "supplier"
        verbose_name_plural = "suppliers"
        ordering = [
            "name",
        ]

    def __str__(self):
        return f"{self.name}"
