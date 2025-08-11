from import_export import resources
from apps.training.models.course_trainer_employee_model import (
    CourseTrainerEmployee,
)


class CourseTrainerEmployeeResource(resources.ModelResource):

    class Meta:
        model = CourseTrainerEmployee
