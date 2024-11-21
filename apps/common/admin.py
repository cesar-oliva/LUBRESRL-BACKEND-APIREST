from django.contrib import admin
from common.models.models_gender import Gender
from common.models.models_address import Address
from common.resources.resources_address import AddressResource
from common.resources.resources_gender import GenderResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

class GenderAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [GenderResource]
    list_display = ('code','description','is_Active') 


class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 


admin.site.register(Gender, GenderAdmin)
admin.site.register(Address, AddressAdmin)

