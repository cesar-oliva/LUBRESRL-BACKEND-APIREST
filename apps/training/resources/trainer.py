from import_export import resources
from apps.training.models.trainer import Trainer

class TrainerResource(resources.ModelResource):

    class Meta:
        model = Trainer