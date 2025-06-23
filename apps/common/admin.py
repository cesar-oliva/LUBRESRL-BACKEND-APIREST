from django.contrib import admin
from apps.common.models.gender import Gender
from apps.common.models.address import Address
from apps.common.models.country import Country
from apps.common.models.city import City
from apps.common.models.state import State
from apps.common.models.town import Town
from apps.common.models.zipCode import ZipCode
from apps.common.resources.address import AddressResource
from apps.common.resources.gender import GenderResource

from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

class GenderAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [GenderResource]
    list_display = ('description','is_active') 


class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_active') 
    
class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_active') 

class CountryAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('-description',) # ordenamiento
    search_fields = ('description',) # busqueda

class StateAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class CityAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id','description','state_id') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class TownAdmin(ImportExportModelAdmin, ModelAdmin): 
    list_display = ('id','description','code') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description','code') # busqueda

class ZipCodeAdmin(ImportExportModelAdmin, ModelAdmin): 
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

