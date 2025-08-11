from import_export import resources
from apps.delivery.models.vehicle_model import Vehicle


class VehicleResource(resources.ModelResource):

    class Meta:
        model = Vehicle
