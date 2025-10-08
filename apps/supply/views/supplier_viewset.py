from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import AllowAny
from apps.supply.models.supplier_model import Supplier
from apps.supply.serializers.supplier_serializer import SupplierSerializer

class SupplierViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    # queryset = Supplier.objects.all().prefetch_related(
    #     "addresses__town__city__state__country"
    # ).order_by('name')
    serializer_class = SupplierSerializer
    queryset = SupplierSerializer.Meta.model.objects.filter(is_active = True)
    lookup_field = 'document_number'
    pagination_class = LimitOffsetPagination

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)

        response["X-Total-Count"] = self.get_queryset().count()
        response["Access-Control-Expose-Headers"] = "X-Total-Count"
        return response

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)


    # @action(detail=False, methods=["get"])
    # def by_town(self, request):
    #     town_id = request.query_params.get("town_id")
    #     if not town_id:
    #         return Response({"error": "town_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        
    #     suppliers = self.get_queryset().filter(addresses__town_id=town_id)
    #     serializer = self.get_serializer(suppliers, many=True)
    #     return Response(serializer.data)

    # @action(detail=False, methods=["get"])
    # def by_cuit(self, request):
    #     cuit = request.query_params.get("cuit")
    #     if not cuit:
    #         return Response({"error": "cuit is required"}, status=status.HTTP_400_BAD_REQUEST)
        
    #     try:
    #         supplier = self.get_queryset().get(cuit=cuit)
    #     except Supplier.DoesNotExist:
    #         return Response({"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND)
        
    #     serializer = self.get_serializer(supplier)
    #     return Response(serializer.data)
    
    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(data=request.data)
    #     if not serializer.is_valid():
    #         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    #     self.perform_create(serializer)
    #     headers = self.get_success_headers(serializer.data)
    #     return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)