from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
from apps.sma.models.solution_planning_model import SolutionPlanning
from apps.sma.resources.task_to_do_resource import TaskToDoResource
from apps.sma.models.task_to_do_model import TaskToDo


class SolutionPlanningInline(StackedInline):
    model = SolutionPlanning
    extra = 0


@admin.register(TaskToDo)
class TaskToDoAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TaskToDoResource]
    inlines = [SolutionPlanningInline]
    list_display = (
        "id",
        "creation_date",
        "description",
        "status_task",
        "is_active",
    )  # muestra los campos en admin
