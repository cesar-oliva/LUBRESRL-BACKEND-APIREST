from import_export import resources, fields
from apps.requirement.models.requirement_evaluation_model import RequirementEvaluation


class RequirementEvaluationResource(resources.ModelResource):
    expiration_date = fields.Field(column_name="expiration_date")

    def dehydrate_expiration_date(self, laboratory_analysis):
        inspection = laboratory_analysis.inspections.order_by(
            "-expiration_date"
        ).first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return ""

    class Meta:
        model = RequirementEvaluation
