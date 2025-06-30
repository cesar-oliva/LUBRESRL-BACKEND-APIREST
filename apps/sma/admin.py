from django.contrib import admin
import os
from apps.sma.models.risk_assessment_model import RiskAssessment
from apps.sma.models.execution_control_model import ExecutionControl
from apps.sma.models.risk_analysis_model import RiskAnalysis
from apps.sma.models.risk_image_model import RiskImage
from apps.sma.models.solution_planning_model import SolutionPlanning
from apps.sma.models.task_to_do_model import TaskToDo
from apps.sma.resources.risk_assessment_resource import RiskAssessmentResource
from apps.sma.resources.execution_control_resource import ExecutionControlResource
from apps.sma.resources.risk_analysis_resource import RiskAnalysisResource
from apps.sma.resources.solution_planning_resource import SolutionPlanningResource
from apps.sma.resources.task_to_do_resource import TaskToDoResource 
from import_export.admin import ImportExportModelAdmin
from django.utils.safestring import mark_safe 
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

class RiskImageInline(StackedInline):
    model = RiskImage
    extra = 1  # Esto define cuántos formularios vacíos se mostrarán por defecto
    
    def image_preview(self, obj):
        baseUrl = os.getenv("BASE_URL")
        
        if obj.riskImage:
            return mark_safe(f'<img src="{baseUrl}{obj.risk_image.url}" width="50" height="50" />')   
        return "No Image"
    image_preview.allow_tags = True
    image_preview.short_description = 'Vista previa de evidencia' 

    list_display = ('imagePreview',)

class RiskAssessmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    list_display = ('date_of_discovery','enterprise','type_of_risk','description','risk_level','employee','is_active')  #muestra los campos en admin
    inlines = [RiskImageInline]

    def images_preview(self, obj):
        images = obj.images.all()
        previews = []
        base_url = os.getenv("BASE_URL")

        for i in range(0, len(images), 3):
            row_images = images[i:i+3]  # Tomamos tres imágenes por vez
            row_html = '<div class="row mb-3 flex">'  # Usamos la clase row de Bootstrap para la fila
            for image in row_images:
                row_html += f'<div class="col-4"><img src="{base_url}{image.riskImage.url}" width="50" height="50"/></div>'
            row_html += '</div>'  # Cerrar el contenedor de la fila
            previews.append(row_html)
          
        return mark_safe(" ".join(previews) if previews else "No Images")
    
    images_preview.short_description = 'Imágenes'

    list_display += ('images_preview',)

class ExecutionControlAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ExecutionControlResource]

class RiskAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAnalysisResource]
    inlines = [TaskToDoInline]    
    list_display = ('risk_assessment','date_of_reviewed','method_used','potencial_impact','employee','is_active')  #muestra los campos en admin
    
""" class SolutionPlanningAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SolutionPlanningResource] """

class TaskToDoAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TaskToDoResource]
    inlines = [SolutionPlanningInline] 
    list_display = ('id','creation_date','description','status_task','is_active')  #muestra los campos en admin

admin.site.register(RiskAssessment, RiskAssessmentAdmin)
admin.site.register(ExecutionControl, ExecutionControlAdmin)
admin.site.register(RiskAnalysis, RiskAnalysisAdmin)
#admin.site.register(SolutionPlanning, SolutionPlanningAdmin)
admin.site.register(TaskToDo, TaskToDoAdmin)
