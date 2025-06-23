from import_export import resources
from apps.training.models.course import Course

class CourseResource(resources.ModelResource):

    class Meta:
        model = Course