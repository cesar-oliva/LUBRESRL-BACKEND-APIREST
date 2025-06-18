from django.contrib import admin
from rrhh.models.employee import Employee
from rrhh.models.contract import Contract
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.socialSecurity import SocialSecurity
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.models.vacationSummary import VacationSummary
from rrhh.models.vacationTrip import VacationTrip

from rrhh.admin.employeeAdmin import EmployeeAdmin
from rrhh.admin.contractAdmin import ContractAdmin
from rrhh.admin.typeOfContractAdmin import TypeOfContractAdmin
from rrhh.admin.employmentAgreementAdmin import EmploymentAgreementAdmin
from rrhh.admin.socialSecurityAdmin import SocialSecurityAdmin
from rrhh.admin.vacationSummaryAdmin import VacationSummaryAdmin
from rrhh.admin.vacationTripAdmin import VacationTripAdmin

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
