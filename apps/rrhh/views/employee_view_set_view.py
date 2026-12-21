from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import LimitOffsetPagination
from apps.rrhh.services.employee_service import EmployeeService
from apps.rrhh.serializers.employee_serializer import SerializerEmployee
from apps.rrhh.permissions import EmployeeModelPermissions


class EmployeeViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerEmployee
    pagination_class = LimitOffsetPagination
    permission_classes = [EmployeeModelPermissions]

    def get_queryset(self):
        return EmployeeService.get_all_employees()

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)

        response["X-Total-Count"] = EmployeeService.get_total_employee_count()
        response["Access-Control-Expose-Headers"] = "X-Total-Count"
        return response

    @action(detail=False, methods=["get"])
    def active_count(self, request):
        count = EmployeeService.get_active_employee_count()
        return Response({"active_count": count})

    @action(detail=False, methods=["get"])
    def gender_count(self, request):
        counts = EmployeeService.get_employee_count_by_gender()
        return Response(counts)

    """ http://192.168.20.253:8084/api/rrhh/employees/active_count/
        http://192.168.20.253:8084/api/rrhh/employees/gender_count/
    """
