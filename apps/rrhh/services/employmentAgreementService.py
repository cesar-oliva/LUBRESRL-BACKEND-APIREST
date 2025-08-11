from apps.rrhh.repositories.employmentAgreementRepository import (
    EmploymentAgreementRepository,
)


class EmploymentAgreementService:

    @staticmethod
    def get_all_agreements():
        return EmploymentAgreementRepository.get_all()

    @staticmethod
    def get_active_agreements():
        return EmploymentAgreementRepository.get_active()

    @staticmethod
    def get_agreement_count():
        return EmploymentAgreementRepository.count_all()
