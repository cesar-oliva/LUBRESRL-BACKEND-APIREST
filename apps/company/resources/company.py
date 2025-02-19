from import_export import resources
from company.models.company import Company

class CompanyResource(resources.ModelResource):

    class Meta:
        model = Company
        import_id_fields = ['cuit']