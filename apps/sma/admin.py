from django.contrib import admin
from sma.models.risk import Risk
from sma.resources.risk import RiskResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
# Register your models here.


class RiskAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskResource]
    list_display = ('id','company','description','typeOfRisk')  #muestra los campos en admin

admin.site.register(Risk, RiskAdmin)