from import_export import resources
from apps.training.models.courseTrainer import CourseTrainer

class CourseTrainerResource(resources.ModelResource):

    class Meta:
        model = CourseTrainer