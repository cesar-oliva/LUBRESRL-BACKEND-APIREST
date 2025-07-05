from django.contrib.admin import SimpleListFilter

class IsActiveFilter(SimpleListFilter):
    title = 'Estado'
    parameter_name = 'is_active'

    def lookups(self, request, model_admin):
        return (
            ('1', 'Activos'),
            ('0', 'Inactivos'),
        )

    def queryset(self, request, queryset):
        if self.value() == '1':
            return queryset.filter(is_active=True)
        elif self.value() == '0':
            return queryset.filter(is_active=False)
        return queryset  
    
