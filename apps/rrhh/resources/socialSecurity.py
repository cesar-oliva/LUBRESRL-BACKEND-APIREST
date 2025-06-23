from import_export import resources
from apps.rrhh.models.socialSecurity import SocialSecurity

class SocialSecurityResource(resources.ModelResource):

    class Meta:
        model = SocialSecurity
        exclude = ('id',)
        import_id_fields = ['code']
        import_order = ('code', 'description','acronym','phone','email')
        export_order = ('code', 'description','acronym','phone','email')