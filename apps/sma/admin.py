from django.contrib import admin
from sma.models.riskAssessment import RiskAssessment
from sma.models.executionControl import ExecutionControl
from sma.models.riskAnalysis import RiskAnalysis
from sma.models.solutionPlanning import SolutionPlanning
from sma.models.taskToDo import TaskToDo
from sma.resources.riskAssessment import RiskAssessmentResource
from sma.resources.executionControl import ExecutionControlResource
from sma.resources.riskAnalysis import RiskAnalysisResource
from sma.resources.solutionPlanning import SolutionPlanningResource
from sma.resources.taskToDo import TaskToDoResource 
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
# Register your models here.

class TaskToDoInline(StackedInline):
    model = TaskToDo
    extra = 0
    field = ('description', 'employee')

class SolutionPlanningInline(StackedInline):
    model = SolutionPlanning
    extra = 0

class RiskAssessmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    list_display = ('dateOfDiscovery','company','typeOfRisk','description','riskLevel', 'employee', 'is_Active')  #muestra los campos en admin
    
class ExecutionControlAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ExecutionControlResource]

class RiskAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAnalysisResource]
    inlines = [TaskToDoInline]    
    list_display = ('riskAssessment','dateOfReviewed','methodUsed','potencialImpact','employee','is_Active')  #muestra los campos en admin

    
class SolutionPlanningAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SolutionPlanningResource]

class TaskToDoAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TaskToDoResource]
    inlines = [SolutionPlanningInline] 

admin.site.register(RiskAssessment, RiskAssessmentAdmin)
admin.site.register(ExecutionControl, ExecutionControlAdmin)
admin.site.register(RiskAnalysis, RiskAnalysisAdmin)
admin.site.register(SolutionPlanning, SolutionPlanningAdmin)
admin.site.register(TaskToDo, TaskToDoAdmin)