from import_export import resources
from company.models.department import Department

class DepartmentResource(resources.ModelResource):

    class Meta:
        model = Department