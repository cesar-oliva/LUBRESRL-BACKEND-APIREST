from django.contrib import admin
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.social_security_model import SocialSecurity
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip

from apps.rrhh.admin.employeeAdmin import EmployeeAdmin
from apps.rrhh.admin.contractAdmin import ContractAdmin
from apps.rrhh.admin.typeOfContractAdmin import TypeOfContractAdmin
from apps.rrhh.admin.employmentAgreementAdmin import EmploymentAgreementAdmin
from apps.rrhh.admin.socialSecurityAdmin import SocialSecurityAdmin
from apps.rrhh.admin.vacationSummaryAdmin import VacationSummaryAdmin
from apps.rrhh.admin.vacationTripAdmin import VacationTripAdmin

def safe_register(model, admin_class):
    try:
        admin.site.register(model, admin_class)
    except admin.sites.AlreadyRegistered:
        pass

safe_register(Employee, EmployeeAdmin)
safe_register(Contract, ContractAdmin)
safe_register(TypeOfContract, TypeOfContractAdmin)
safe_register(SocialSecurity, SocialSecurityAdmin)
safe_register(EmploymentAgreement, EmploymentAgreementAdmin)
safe_register(VacationSummary, VacationSummaryAdmin)
safe_register(VacationTrip, VacationTripAdmin)
