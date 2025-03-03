from import_export import resources
from training.models.trainer import Trainer

class TrainerResource(resources.ModelResource):

    class Meta:
        model = Trainer