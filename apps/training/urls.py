from django.urls import path, include
from rest_framework import routers
from training.views.course import CourseViewSet


router = routers.DefaultRouter()
router.register(r'course',CourseViewSet)
#router.register(r'Instructor',InstructorViewSet)
#router.register(r'Class',ClassViewSet)


urlpatterns =[
    path('',include(router.urls))
]