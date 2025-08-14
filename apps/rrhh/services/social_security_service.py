from apps.rrhh.repositories.social_security_repository import (
    SocialSecurityRepository,
)


class SocialSecurityService:

    @staticmethod
    def get_all_social_security():
        return SocialSecurityRepository.get_all()
