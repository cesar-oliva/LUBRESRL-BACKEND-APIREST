from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from apps.tenant.admin.admin_sites import tenant_admin_site
from apps.rrhh.admin.employeeAdmin import EmployeeAdmin
from apps.rrhh.models.employee import Employee

tenant_admin_site.register(Employee, EmployeeAdmin)
tenant_admin_site.register(User, UserAdmin)
tenant_admin_site.register(Group, GroupAdmin)

# Registra también tus modelos de las apps de tenant (rrhh, sma, etc.)