from import_export import resources
from training.models.course import Course

class CourseResource(resources.ModelResource):

    class Meta:
        model = Course