from import_export import resources
from rrhh.models.models_employee import Employee

class EmployeeResource(resources.ModelResource):

    class Meta:
        model = Employee 