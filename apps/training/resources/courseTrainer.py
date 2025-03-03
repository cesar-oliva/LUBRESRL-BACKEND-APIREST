from import_export import resources
from training.models.courseTrainer import CourseTrainer

class CourseTrainerResource(resources.ModelResource):

    class Meta:
        model = CourseTrainer