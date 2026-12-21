from import_export import resources
from apps.supply.models.income_tax_model import IncomeTax


class IncomeTaxResource(resources.ModelResource):

    class Meta:
        model = IncomeTax

