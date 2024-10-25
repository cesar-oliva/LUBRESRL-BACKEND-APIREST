from import_export import resources
from api.models.employee import Employee

class EmployeeResource(resources.ModelResource):

    class Meta:
        model = Employee 