from import_export import resources
from apps.training.models.course_trainer_model import CourseTrainer


class CourseTrainerResource(resources.ModelResource):

    class Meta:
        model = CourseTrainer
