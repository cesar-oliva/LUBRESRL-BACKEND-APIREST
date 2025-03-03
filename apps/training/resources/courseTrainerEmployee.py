from import_export import resources
from training.models.courseTrainerEmployee import CourseTrainerEmployee

class CourseTrainerEmployeeResource(resources.ModelResource):

    class Meta:
        model = CourseTrainerEmployee