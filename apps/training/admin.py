from django.contrib import admin
from training.models.course import Course
from training.resources.course import CourseResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

# Register your models here.
class CourseAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [CourseResource]
    list_display = ('description','is_Active') 


admin.site.register(Course, CourseAdmin)