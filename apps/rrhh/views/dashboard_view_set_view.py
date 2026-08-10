from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.rrhh.services.employee_service import EmployeeService


class DashboardViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        active_employees_count = EmployeeService.get_active_employee_count()
        quantity_by_gender = EmployeeService.get_employee_count_by_gender()

        return Response(
            {
                "active_employees_count": active_employees_count,
                "quantity_by_gender": quantity_by_gender,
            }
        )
