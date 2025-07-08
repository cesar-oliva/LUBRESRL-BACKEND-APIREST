from import_export import resources
from apps.sma.models.fire_extinguisher_model import FireExtinguisher

class FireExtinguisherResource(resources.ModelResource):

    class Meta:
        model = FireExtinguisher