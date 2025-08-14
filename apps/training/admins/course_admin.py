from django.contrib import admin
from apps.training.models.course_model import Course
from apps.training.resources.course_resource import CourseResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Course)
class CourseAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CourseResource]
    list_display = ("title", "content", "is_active")
