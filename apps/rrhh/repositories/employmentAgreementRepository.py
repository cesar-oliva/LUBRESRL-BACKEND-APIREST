from apps.rrhh.models.employmentAgreement import EmploymentAgreement
from django.db.models import Count
from datetime import date

class EmploymentAgreementRepository:

    @staticmethod
    def get_all():
        return EmploymentAgreement.objects.all()

    @staticmethod
    def get_active():
        return EmploymentAgreement.objects.filter(is_active=True)

    @staticmethod
    def count_all():
        return EmploymentAgreement.objects.count()