from apps.rrhh.models.contract import Contract
from django.db import models
from django.utils import timezone
from datetime import date

class ContractRepository:

    @staticmethod
    def get_all():
        return Contract.objects.all()

    @staticmethod
    def get_active():
        return Contract.objects.filter(is_active=True)

    @staticmethod
    def count_all():
        return Contract.objects.count()

    @staticmethod
    def get_by_type(type_id):
        return Contract.objects.filter(type_contract_id=type_id)

    @staticmethod
    def get_expired():
        today = date.today()
        return Contract.objects.filter(end_date__lt=today)

    @staticmethod
    def get_active_between_dates(start, end):
        return Contract.objects.filter(
            is_active=True,
            start_date__gte=start,
            end_date__lte=end
        )

    @staticmethod
    def count_by_status():
        return Contract.objects.values('is_active').annotate(count=models.Count('id'))