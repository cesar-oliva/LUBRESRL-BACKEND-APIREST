from import_export import resources
from apps.rrhh.models.employee_model import Employee


class EmployeeResource(resources.ModelResource):

    class Meta:
        model = Employee
        import_id_fields = ["cuil"]
        import_order = (
            "dni",
            "first_name",
            "last_name",
            "phone",
            "email",
            "cuil",
            "addres_id",
            "gender_id",
            "is_Active",
        )
        export_order = (
            "dni",
            "first_name",
            "last:_name",
            "phone",
            "email",
            "cuil",
            "addres_id",
            "gender_id",
            "is_Active",
        )
