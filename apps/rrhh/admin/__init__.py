import apps

from rrhh.admin.employeeAdmin import EmployeeAdmin
from rrhh.admin.contractAdmin import ContractAdmin
from rrhh.admin.typeOfContractAdmin import TypeOfContractAdmin
from rrhh.admin.employmentAgreementAdmin import EmploymentAgreementAdmin
from rrhh.admin.socialSecurityAdmin import SocialSecurityAdmin
from rrhh.admin.vacationTripAdmin import VacationTripAdmin
from rrhh.admin.vacationSummaryAdmin import VacationSummaryAdmin

from django.contrib import admin
from rrhh.models.employee import Employee
from rrhh.models.contract import Contract
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.socialSecurity import SocialSecurity
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.models.vacationTrip import VacationTrip 
from rrhh.models.vacationSummary import VacationSummary 

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(EmploymentAgreement, EmploymentAgreementAdmin)
admin.site.register(VacationTrip, VacationTripAdmin) 
admin.site.register(VacationSummary, VacationSummaryAdmin) 
