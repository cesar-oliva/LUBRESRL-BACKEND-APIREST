import apps

from rrhh.admin.employee_admin import EmployeeAdmin
from rrhh.admin.contract_admin import ContractAdmin
from rrhh.admin.type_of_contract_admin import TypeOfContractAdmin
from rrhh.admin.employment_agreement_admin import EmploymentAgreementAdmin
from rrhh.admin.social_security_admin import SocialSecurityAdmin
from rrhh.admin.vacation_trip_admin import VacationTripAdmin
 
from django.contrib import admin
from rrhh.models.employee import Employee
from rrhh.models.contract import Contract
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.socialSecurity import SocialSecurity
from rrhh.models.employmentAgreement import EmploymentAgreement
from rrhh.models.vacationTrip import VacationTrip 

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(EmploymentAgreement, EmploymentAgreementAdmin)
admin.site.register(VacationTrip, VacationTripAdmin) 