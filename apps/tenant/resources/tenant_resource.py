from import_export import resources
from tenant.models.tenant_model import Tenant

class TenantResource(resources.ModelResource):

    class Meta:
        model = Tenant
        import_id_fields = ['cuit']