from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from datetime import datetime
from rest_framework import status
from rest_framework.pagination import LimitOffsetPagination
from apps.rrhh.serializers.contract_serializer import SerializerContract
from apps.rrhh.services.contract_service import ContractService


class ContractViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerContract
    pagination_class = LimitOffsetPagination

    def get_queryset(self):
        return ContractService.get_all_contracts()

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)

        response["X-Total-Count"] = ContractService.get_total_contract_count()
        response["Access-Control-Expose-Headers"] = "X-Total-Count"
        return response

    @action(detail=False, methods=["get"])
    def active_contracts(self, request):
        active = ContractService.get_active_contracts()
        serializer = self.get_serializer(active, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def expired(self, request):
        expired_contracts = ContractService.get_expired_contracts()
        serializer = self.get_serializer(expired_contracts, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def by_type(self, request):
        type_id = request.query_params.get("type_id")
        if not type_id:
            return Response(
                {"error": "type_id is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        contracts = ContractService.get_contracts_by_type(type_id)
        serializer = self.get_serializer(contracts, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def active_between(self, request):
        start = request.query_params.get("start")
        end = request.query_params.get("end")
        if not start or not end:
            return Response(
                {"error": "start and end dates are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            start_date = datetime.strptime(start, "%Y-%m-%d").date()
            end_date = datetime.strptime(end, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {"error": "Invalid date format. Use YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        contracts = ContractService.get_contracts_active_between(
            start_date, end_date
        )
        serializer = self.get_serializer(contracts, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def count_by_status(self, request):
        data = ContractService.get_contract_count_by_status()
        return Response(data)

    """ http://lubresrl.localhost/:8084/api/rrhh/contracts/active_contracts/
        http://lubresrl.localhost/:8084/api/rrhh/contracts/by_type/?type_id=1
        http://lubresrl.localhost/:8084/api/rrhh/contracts/active_between/?start=2024-01-01&end=2024-12-31
        http://lubresrl.localhost/:8084/api/rrhh/contracts/count_by_status/
    """
