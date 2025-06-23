from django.contrib import admin
from apps.rrhh.models.employee import Employee
from apps.rrhh.models.contract import Contract
from apps.rrhh.models.typeOfContract import TypeOfContract
from apps.rrhh.models.socialSecurity import SocialSecurity
from apps.rrhh.models.employmentAgreement import EmploymentAgreement
from apps.rrhh.models.vacationSummary import VacationSummary
from apps.rrhh.models.vacationTrip import VacationTrip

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
