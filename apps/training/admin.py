from django.contrib import admin
from training.models.course import Course
from rrhh.models.employee import Employee
from training.models.trainer import Trainer
from training.models.courseTrainer import CourseTrainer
from training.models.courseTrainerEmployee import CourseTrainerEmployee
from training.resources.course import CourseResource
from training.resources.trainer import TrainerResource
from training.resources.courseTrainer import CourseTrainerResource
from training.resources.courseTrainerEmployee import CourseTrainerEmployeeResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline

# Register your models here.

class CourseTrainerEmployeeInline(StackedInline):
    model = CourseTrainerEmployee
    extra = 1  # Cuántas filas vacías se mostrarán por defecto
    fields = ('employee', 'evaluation')  # Los campos que se mostrarán en el inline
    verbose_name = 'Empleado'
    verbose_name_plural = 'Empleados Asignados'

class CourseAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CourseResource]


class TrainerAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TrainerResource]


class CourseTrainerAdmin(ImportExportModelAdmin, ModelAdmin):
    inlines = [CourseTrainerEmployeeInline]  # Agregar el inline para mostrar empleados


class CourseTrainerEmployeeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CourseTrainerEmployeeResource]

admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(CourseTrainer, CourseTrainerAdmin)
admin.site.register(CourseTrainerEmployee, CourseTrainerEmployeeeAdmin)
