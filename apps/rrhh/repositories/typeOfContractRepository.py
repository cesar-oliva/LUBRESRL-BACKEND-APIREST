from apps.rrhh.models.typeOfContract import TypeOfContract

class TypeOfContractRepository:

    @staticmethod
    def get_all():
        return TypeOfContract.objects.all()