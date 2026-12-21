from import_export import resources, fields
from apps.sma.models.fire_extinguisher_model import FireExtinguisher


class FireExtinguisherResource(resources.ModelResource):
    expiration_date = fields.Field(column_name="expiration_date")

    def dehydrate_expiration_date(self, extinguisher):
        inspection = extinguisher.inspections.order_by(
            "-expiration_date"
        ).first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return ""

    class Meta:
        model = FireExtinguisher
        fields = (
            "id",
            "serial_number",
            "brand",
            "kind",
            "weight_kg",
            "department_business_unit",
            "location",
            "hydraulic_test_year",
            "expiration_date",
        )
