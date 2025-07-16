from apps.rrhh.models.employee_model import Employee
from apps.common.models.gender_model import Gender
from datetime import date

def create_test_employee(**overrides):
    # Crea o usa un género de prueba
    gender = Gender.objects.first()
    if not gender:
        gender = Gender.objects.create(description ='Male')

    defaults = {
        'cuil': '20304050607',  
        'dni': '12345678',
        'first_name': 'Juan',
        'last_name': 'Pérez',
        'birth_date': date(1990, 1, 1),
        'gender': gender,
        'phone': '1234567890',
        'email': 'juan@example.com',
    }
    defaults.update(overrides)
    return Employee.objects.create(**defaults)


from apps.rrhh.models.contract_model import Contract
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.rrhh.models.social_security_model import  SocialSecurity
from datetime import date

def create_test_contract(**overrides):

    employee = overrides.get('employee') or create_test_employee()
    
    type_contract = TypeOfContract.objects.first()
    if not type_contract:
        type_contract = TypeOfContract.objects.create(description='Indefinido')

    employment_agreement = EmploymentAgreement.objects.first()
    if not employment_agreement:
        employment_agreement = EmploymentAgreement.objects.create(description='Convenio General')

    social_security = SocialSecurity.objects.first()
    if not social_security:
        social_security = SocialSecurity.objects.create(description='Obra Social General')

    defaults = {
        'employee': employee,
        'type_contract': type_contract,
        'employment_agreement': employment_agreement,
        'social_security': social_security,
        'start_date': date(2020, 1, 1),
        'end_date': None,
    }
    defaults.update(overrides)
    return Contract.objects.create(**defaults)

from datetime import date
from apps.rrhh.models.vacation_trip_model import VacationTrip

def create_test_vacation_trip(**overrides):
    defaults = {
        'vacation_summary': overrides.get('vacation_summary'),  # Este es obligatorio, no podemos poner uno por defecto si no tenemos contexto
        'state': 'approved',
        'start_date': date.today()-14,
        'end_date': date.today(),
        # otros campos obligatorios con valores por defecto si los hay...
    }

    if defaults['vacation_summary'] is None:
        raise ValueError("vacation_summary is required to create a VacationTrip")

    defaults.update(overrides)
    return VacationTrip.objects.create(**defaults)