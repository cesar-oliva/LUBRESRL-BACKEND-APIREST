from import_export import resources, fields
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.services.vacation_summary_service import VacationSummaryService
from apps.rrhh.services.vacation_trip_service import VacationTripService
from apps.common.utils.formatting_text_util import FormatterText


class VacationSummaryResource(resources.ModelResource):
    full_name = fields.Field(column_name="full_name")
    total_taken_days = fields.Field(column_name="total_taken_days")
    total_remaining_days = fields.Field(column_name="total_remaining_days")
    total_requested_days = fields.Field(column_name="total_requested_days")

    class Meta:
        model = VacationSummary
        fields = (
            "id",
            "contract",
            "full_name",
            "period",
            "total_vacation_days",
            "total_taken_days",
            "total_requested_days",
            "total_remaining_days",
        )
        export_order = fields  # mantiene el orden
        

    def get_full_name(self, obj):
        return FormatterText.title_case(obj.contract.employee.get_full_name())

    def get_total_requested_days(self, obj):
        return VacationTripService.calculate_total_requested_days_value(obj)

    def get_total_taken_days(self, obj):
        return VacationSummaryService.calculate_total_days_taken_value(obj)

    def get_total_remaining_days(self, obj):
        return VacationSummaryService.calculate_total_remaining_days_value(
            obj
        )

    def dehydrate_full_name(self, obj):
        return self.get_full_name(obj)

    def dehydrate_total_requested_days(self, obj):
        return self.get_total_requested_days(obj)

    def dehydrate_total_taken_days(self, obj):
        return self.get_total_taken_days(obj)

    def dehydrate_total_remaining_days(self, obj):
        return self.get_total_remaining_days(obj)
