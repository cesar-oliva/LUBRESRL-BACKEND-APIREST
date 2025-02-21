from django.contrib import admin
from sma.models.riskAssessment import RiskAssessment
from sma.models.executionControl import ExecutionControl
from sma.models.riskAnalysis import RiskAnalysis
from sma.models.solutionPlanning import SolutionPlanning
from sma.models.task import Task
from sma.resources.riskAssessment import RiskAssessmentResource
from sma.resources.executionControl import ExecutionControlResource
from sma.resources.riskAnalysis import RiskAnalysis
from sma.resources.solutionPlanning import SolutionPlanning
from sma.resources.task import TaskResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
# Register your models here.

class TaskInline(StackedInline):
    model = Task
    extra = 0
    list_display = ('description', 'observations','statusTask','dateClosingTask','employee')

class RiskAssessmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    list_display = ('id','company','description','typeOfRisk')  #muestra los campos en admin
    
class ExecutionControlAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]

class RiskAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    inlines = [TaskInline]
    
class SolutionPlanningAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    
class TaskAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]

admin.site.register(RiskAssessment, RiskAssessmentAdmin)
admin.site.register(ExecutionControl, ExecutionControlAdmin)
admin.site.register(RiskAnalysis, RiskAnalysisAdmin)
admin.site.register(SolutionPlanning, SolutionPlanningAdmin)
admin.site.register(Task, TaskAdmin)