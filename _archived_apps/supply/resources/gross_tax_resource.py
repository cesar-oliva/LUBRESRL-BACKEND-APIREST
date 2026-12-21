from import_export import resources
from apps.supply.models.gross_tax_model import GrossTax


class GrossTaxResource(resources.ModelResource):

    class Meta:
        model = GrossTax

