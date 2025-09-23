from import_export import resources
from apps.supply.models.withholding_model import Withholding


class WithholdingResource(resources.ModelResource):

    class Meta:
        model = Withholding
        import_id_fields = ('tax_code',)  
        fields = ('tax_code', 'name', 'default_tax_rate')
        exclude = ('id',)
