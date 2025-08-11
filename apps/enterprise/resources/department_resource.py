from import_export import resources
from apps.enterprise.models.department_model import Department


class DepartmentResource(resources.ModelResource):

    class Meta:
        model = Department
