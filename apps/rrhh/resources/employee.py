from import_export import resources
from rrhh.models.employee import Employee

class EmployeeResource(resources.ModelResource):

    class Meta:
        model = Employee
        import_id_fields = ['cuil']
        import_order = ('dni', 'firstName','lastName','phone','email','cuil','addres_id','gender_id','isActive')
        export_order = ('dni', 'firstName','lastName','phone','email','cuil','addres_id','gender_id','isActive')