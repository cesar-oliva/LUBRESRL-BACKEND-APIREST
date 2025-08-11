from apps.rrhh.repositories.socialSecurityRepository import (
    SocialSecurityRepository,
)


class SocialSecurityService:

    @staticmethod
    def get_all_social_security():
        return SocialSecurityRepository.get_all()
