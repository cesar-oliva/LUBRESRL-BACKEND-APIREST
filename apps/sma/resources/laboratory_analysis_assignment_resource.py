from import_export import resources, fields
from apps.sma.models.laboratory_analysis_assignment_model import LaboratoryAnalysisAssignment

class LaboratoryAnalysisAssignmentResource(resources.ModelResource):
    expiration_date = fields.Field(column_name='expiration_date')

    def dehydrate_expiration_date(self, laboratory_analysis):
        inspection = laboratory_analysis.inspections.order_by('-expiration_date').first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return '' 

    class Meta:
        model = LaboratoryAnalysisAssignment
        fields = (
            'id',
            'sampling_point',
            'usage',
            'water_supply_system',
            'department_business_unit',
            'validity_in_days',
            'expiration_date',
        )

