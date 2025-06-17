from rest_framework import viewsets
from rest_framework.response import Response
from django.db.models import Count
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.decorators import action
from rrhh.models.employee import Employee
from rrhh.serializers.employee import SerializerEmployee

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = SerializerEmployee
    pagination_class = LimitOffsetPagination  # 👈 Habilita paginación

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)

        # Agregar siempre el header, incluso si no hay paginación
        response['X-Total-Count'] = queryset.count()
        response['Access-Control-Expose-Headers'] = 'X-Total-Count'

        return response

    # Métodos auxiliares si los usas luego
    def get_all_active_employees(self):
        return Employee.objects.filter(is_active=True).count()

    def get_quantity_by_gender(self):
        return {
            'male': Employee.objects.filter(gender_id=2, is_active=True).count(),
            'female': Employee.objects.filter(gender_id=1, is_active=True).count()
        }
