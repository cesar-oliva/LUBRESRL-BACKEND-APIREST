from django.contrib import admin
from common.models.gender import Gender
from common.models.address import Address
from common.models.country import Country
from common.models.city import City
from common.models.state import State
from common.models.town import Town
from common.models.zipCode import ZipCode
from common.resources.address import AddressResource
from common.resources.gender import GenderResource

from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

class GenderAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [GenderResource]
    list_display = ('code','description','is_Active') 


class AddressAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 
    
class AddressAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 

class CountryAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('-description',) # ordenamiento
    search_fields = ('description',) # busqueda

class StateAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class CityAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = ('id','description','state_id') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

class TownAdmin(ImportExportModelAdmin, admin.ModelAdmin): 
    list_display = ('id','description','code') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description','code') # busqueda

class ZipCodeAdmin(ImportExportModelAdmin, admin.ModelAdmin): 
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

