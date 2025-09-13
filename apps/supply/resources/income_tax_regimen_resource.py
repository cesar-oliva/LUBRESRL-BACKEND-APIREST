from import_export import resources
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen


class IncomeTaxRegimenResource(resources.ModelResource):

    class Meta:
        model = IncomeTaxRegimen

