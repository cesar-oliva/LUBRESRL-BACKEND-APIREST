from import_export import resources
from rrhh.models.employee import Employee

class EmployeeResource(resources.ModelResource):

    class Meta:
        model = Employee
        import_id_fields = ['cuil']
        import_order = ('dni', 'first_mame','last_name','phone','email','cuil','addres_id','gender_id','social_security_id','is_Active')
        export_order = ('dni', 'first_mame','last_name','phone','email','cuil','addres_id','gender_id','social_security_id','is_Active')