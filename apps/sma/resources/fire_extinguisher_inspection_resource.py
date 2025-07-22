from import_export import resources
from apps.sma.models.fire_extinguisher_inspection_report_model import FireExtinguisherInspection

class FireExtinguisherInspectionResource(resources.ModelResource):

    class Meta:
        model = FireExtinguisherInspection