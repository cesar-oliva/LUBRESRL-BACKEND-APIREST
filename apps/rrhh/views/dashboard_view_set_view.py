from requests import Response
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.serializers.gender_quantity_serializer import GenderQuantity


class DashboardViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = GenderQuantity

    def list(self, request, *args, **kwargs):
        # Obtener todos los empleados de la base de datos
        employees = self.get_queryset()

        # Serializar los empleados
        serializer = self.get_serializer(employees, many=True)

        # Datos adicionales
        all_active_employees = self.get_all_active_employees()
        quantity_by_gender = self.get_quantity_by_gender()

        # Agregar la información adicional al final de la respuesta
        response_data = serializer.data
        response_data.append(
            {
                "all_active_employees": all_active_employees,
                "quantity_by_gender": quantity_by_gender,
            }
        )

        return Response(response_data)

    def getAllActiveEmployees(self):
        # Obtener la cantidad de los empleados activos
        active_employees_count = Employee.objects.filter(
            is_Active=True
        ).count()
        return active_employees_count

    def getQuantityByGender(self):
        # Obtener la cantidad de empleados por género
        male_count = Employee.objects.filter(
            gender_id=2, is_Active=True
        ).count()
        female_count = Employee.objects.filter(
            gender_id=1, is_Active=True
        ).count()
        return female_count
