from import_export import resources
from apps.supply.models.tax_regimen_model import TaxRegimen


class TaxRegimenResource(resources.ModelResource):

    class Meta:
        model = TaxRegimen

