from apps.rrhh.models.type_of_contract_model import TypeOfContract
from django.db.models import QuerySet


class TypeOfContractRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[TypeOfContract]:
        return TypeOfContract.objects.using(self.db_alias).all()
