from apps.abstract.models.person_model import Person
from django.db.models import Count

class PersonRepository:
    @staticmethod
    def get_all_active():
        return Person.objects.filter(is_Active=True)

    @staticmethod
    def count_by_gender():
        queryset = (
            Person.objects.filter(is_Active=True)
            .values('gender__name')
            .annotate(count=Count('id'))
        )
        return {
            entry['gender__name']: entry['count']
            for entry in queryset
        }