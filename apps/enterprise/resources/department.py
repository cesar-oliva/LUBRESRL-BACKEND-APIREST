from import_export import resources
from enterprise.models.department import Department

class DepartmentResource(resources.ModelResource):

    class Meta:
        model = Department