from django.contrib import admin
from common.models.models_gender import Gender
from common.models.models_address import Address
from common.models.models_country import Country
from common.models.models_city import City
from common.models.models_state import State
from common.models.models_town import Town
from common.models.models_zipCode import ZipCode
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
    
class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 

class CountryAdmin(ImportExportModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('-description',) # ordenamiento
    search_fields = ('description',) # busqueda

class StateAdmin(ImportExportModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class CityAdmin(ImportExportModelAdmin):
    list_display = ('id','description','state_id') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class TownAdmin(ImportExportModelAdmin): 
    list_display = ('id','description','code') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description','code') # busqueda

class ZipCodeAdmin(ImportExportModelAdmin): 
    list_display = ('code',) # campos que se muestran
    ordering = ('code',) # ordenamiento
    search_fields = ('code',) # busqueda

admin.site.register(Gender, GenderAdmin)
admin.site.register(Address, AddressAdmin)
admin.site.register(Country, CountryAdmin)
admin.site.register(City, CityAdmin)
admin.site.register(Town, TownAdmin)
admin.site.register(State, StateAdmin)
admin.site.register(ZipCode, ZipCodeAdmin)

