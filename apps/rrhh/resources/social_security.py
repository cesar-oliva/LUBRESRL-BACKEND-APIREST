from import_export import resources
from rrhh.models.social_security import SocialSecurity

class SocialSecurityResource(resources.ModelResource):

    class Meta:
        model = SocialSecurity
        exclude = ('id',)
        import_id_fields = ['code']
        import_order = ('code', 'description','acronym','phone','email')
        export_order = ('code', 'description','acronym','phone','email')