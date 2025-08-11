from import_export import resources
from apps.enterprise.models.enterprise_model import Enterprise


class EnterpriseResource(resources.ModelResource):

    class Meta:
        model = Enterprise
        import_id_fields = ["cuit"]
