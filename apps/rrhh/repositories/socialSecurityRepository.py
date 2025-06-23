from apps.rrhh.models.socialSecurity import SocialSecurity

class SocialSecurityRepository:

    @staticmethod
    def get_all():
        return SocialSecurity.objects.all()