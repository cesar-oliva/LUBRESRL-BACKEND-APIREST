from django.urls import path, include
from rest_framework import routers
from apps.training.views.course_view import CourseViewSet
from apps.training.views.trainer_view import TrainerViewSet
from apps.training.views.course_trainer_view import CourseTrainerViewSet
from apps.training.views.course_trainer_employee_view import (
    CourseTrainerEmployeeViewSet,
)

router = routers.DefaultRouter()
router.register(r"course", CourseViewSet)
router.register(r"instructor", TrainerViewSet)
router.register(r"coursetrainer", CourseTrainerViewSet)
router.register(r"course_trainer_employee", CourseTrainerEmployeeViewSet)

urlpatterns = [path("", include(router.urls))]
