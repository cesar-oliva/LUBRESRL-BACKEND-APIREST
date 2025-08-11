from datetime import timezone
from django.contrib import admin
from apps.training.models.course_model import Course
from django.db.models import Avg
from apps.training.models.trainer_model import Trainer
from apps.training.models.course_trainer_model import CourseTrainer
from apps.training.models.course_trainer_employee_model import (
    CourseTrainerEmployee,
)
from apps.training.resources.course_resource import CourseResource
from apps.training.resources.trainer_resource import TrainerResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline

# Register your models here.


class CourseTrainerEmployeeInline(StackedInline):
    model = CourseTrainerEmployee
    extra = 1  # Cuántas filas vacías se mostrarán por defecto
    # Los campos que se mostrarán en el inline
    fields = ("employee", "evaluation")
    verbose_name = "Empleado"
    verbose_name_plural = "Empleados Asignados"


class CourseAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CourseResource]
    list_display = ("title", "content", "is_active")


class TrainerAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TrainerResource]
    list_display = (
        "last_name",
        "first_name",
        "profession",
        "enrollment",
        "expiration",
        "is_active",
    )


class CourseTrainerAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    inlines = [CourseTrainerEmployeeInline]
    list_display = (
        "period",
        "performed_date",
        "course",
        "trainer",
        "start_time",
        "end_time",
        "average_evaluation",
        "employee_count",
        "is_active",
    )

    def average_evaluation(self, obj):
        # Obtener el promedio de las evaluaciones de los empleados asociados a
        # este CourseTrainer
        evaluations = CourseTrainerEmployee.objects.filter(course_trainer=obj)

        if evaluations.exists():
            # Calculamos el promedio de las evaluaciones
            return evaluations.aggregate(Avg("evaluation"))["evaluation__avg"]
        return "No evaluado"  # Si no hay evaluaciones, mostramos el mensaje

    average_evaluation.short_description = "eval. promedio"

    def employee_count(self, obj):
        # Contar el número de empleados asociados con este CourseTrainer
        return CourseTrainerEmployee.objects.filter(course_trainer=obj).count()

    employee_count.short_description = "# asistentes"

    def is_active(self, obj):
        # Puedes agregar una lógica para determinar si el CourseTrainer está activo
        # Por ejemplo, si el `performed_date` es en el pasado y la fecha de
        # cierre aún no ha llegado.
        return obj.performed_date >= timezone.now().date()  # Lógica de ejemplo

    is_active.boolean = (
        True  # Esto hace que se muestre como un icono de activado/desactiv
    )


admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(CourseTrainer, CourseTrainerAdmin)
