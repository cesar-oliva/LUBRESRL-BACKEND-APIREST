from django.urls import path, include
from rest_framework import routers
from training.views.course import CourseViewSet
from training.views.trainer import TrainerViewSet
from training.views.courseTrainer import CourseTrainerViewSet
from training.views.courseTrainerEmployee import CourseTrainerEmployeeViewSet

router = routers.DefaultRouter()
router.register(r'course',CourseViewSet)
router.register(r'instructor',TrainerViewSet)
router.register(r'coursetrainer',CourseTrainerViewSet)
router.register(r'course_trainer_employee',CourseTrainerEmployeeViewSet)

urlpatterns =[
    path('',include(router.urls))
]