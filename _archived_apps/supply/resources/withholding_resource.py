from import_export import resources, fields
from apps.supply.models.withholding_model import Withholding

class WithholdingResource(resources.ModelResource):
    tax_code = fields.Field(
        attribute="tax_code",
        column_name="tax_code"
    )

    class Meta:
        model = Withholding
        import_id_fields = ("tax_code",)   # se usa como "id"
        fields = ("tax_code", "name", "default_tax_rate")
        skip_unchanged = True
        report_skipped = True