from import_export import resources
from apps.enterprise.models.supplier_model import Supplier

class SupplierResource(resources.ModelResource):

    class Meta:
        model = Supplier
        import_id_fields = ['cuit']