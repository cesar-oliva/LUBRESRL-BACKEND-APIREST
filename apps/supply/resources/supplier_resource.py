from import_export import resources
from apps.supply.models.supplier_model import Supplier


class SupplierResource(resources.ModelResource):

    class Meta:
        model = Supplier
        import_id_fields = ["document_number"]  # se usa como "id"
