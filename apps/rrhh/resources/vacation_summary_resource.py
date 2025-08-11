from import_export import resources, fields
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.services.vacationSummaryService import VacationSummaryService


class VacationSummaryResource(resources.ModelResource):

    # Definir campos personalizados utilizando `Field`
    full_name = fields.Field(column_name="full_name")
    total_taken_days = fields.Field(column_name="total_taken_days")
    total_remaining_days = fields.Field(column_name="total_remaining_days")
    total_requested_days = fields.Field(column_name="total_requested_days")

    class Meta:
        model = VacationSummary
        # Agregar los campos para exportar
        fields = (
            "contract",
            "full_name",
            "period",
            "total_vacation_days",
            "total_taken_days",
            "total_requested_days",
            "total_remaining_days",
        )

    # Métodos para obtener los valores calculados
    def get_full_name(self, obj):
        return VacationSummaryService.get_employee_full_name(obj)

    def get_total_requested_days(self, obj):
        return VacationSummaryService.calculate_total_requested_days_aproved_value(
            obj
        )

    def get_remaining_days(self, obj):
        return VacationSummaryService.calculate_remaining_days_value(obj)

    def get_in_progress_days(self, obj):
        return VacationSummaryService.calculate_total_requested_days_value(obj)

    # Métodos `dehydrate_*` para calcular los valores al exportar
    def dehydrate_full_name(self, obj):
        return self.get_full_name(obj)

    def dehydrate_total_requested_days(self, obj):
        return self.get_total_requested_days(obj)

    def dehydrate_remaining_days(self, obj):
        return self.get_remaining_days(obj)

    def dehydrate_in_progress_days(self, obj):
        return self.get_in_progress_days(obj)
