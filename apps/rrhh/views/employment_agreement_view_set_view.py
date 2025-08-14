from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from apps.rrhh.services.employment_agreement_service import (
    EmploymentAgreementService,
)
from apps.rrhh.serializers.employment_agreement_serializer import (
    SerializerEmploymentAgreement,
)


class EmploymentAgreementViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerEmploymentAgreement
    pagination_class = LimitOffsetPagination

    def get_queryset(self):
        return EmploymentAgreementService.get_all_agreements()

    @action(detail=False, methods=["get"])
    def active(self, request):
        agreements = EmploymentAgreementService.get_active_agreements()
        page = self.paginate_queryset(agreements)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(agreements, many=True)
        return Response(serializer.data)
