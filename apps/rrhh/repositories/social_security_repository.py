from apps.rrhh.models.social_security_model import SocialSecurity
from django.db.models import QuerySet


class SocialSecurityRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[SocialSecurity]:
        return SocialSecurity.objects.using(self.db_alias).all()
