from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import AllowAny, IsAuthenticated

from apps.supply.models.supplier_model import Supplier
from apps.supply.serializers.supplier_list_serializer import SupplierListSerializer
from apps.supply.serializers.supplier_create_serializer import SupplierCreateSerializer
from apps.supply.serializers.supplier_details_serializer import SupplierDetailSerializer
from apps.supply.services.supplier_service import SupplierService

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiTypes

from apps.common.responses.message_response import MessageResponse
from apps.common.responses.message_response_schema import message_response_schema


class SupplierViewSet(viewsets.ModelViewSet):
    """
    ViewSet de Supplier.

    Responsabilidades:
    - Exponer CRUD de Supplier
    - Delegar lógica de negocio al Service Layer
    - Definir serializers por acción
    """
    permission_classes = [AllowAny]
    #permission_classes = [IsAuthenticated]
    #authentication_classes = [JWTAuthentication]
    pagination_class = LimitOffsetPagination
    lookup_field = "document_number"
    lookup_url_kwarg = "document_number"

    # -----------------------------
    # RETRIEVE (DETAIL)
    # -----------------------------
    @extend_schema(
        summary="Get supplier detail with document number",
        parameters=[
            OpenApiParameter(
                name="document_number",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.PATH,
                description="Supplier document number"
            )
        ],
        responses=SupplierDetailSerializer,
        tags=["Suppliers"],
    )
    
    def retrieve(self, request, *args, **kwargs):
        """
        Obtiene el detalle de un proveedor por document_number.

        - Busca el proveedor activo
        - Serializa con SupplierDetailSerializer
        - Devuelve respuesta envuelta en MessageResponse
        """
        instance = self.get_object()
        return MessageResponse(
            data=SupplierDetailSerializer(instance).data,
            message="Supplier retrieved successfully",
            status=status.HTTP_200_OK
        )

    # -----------------------------
    # QUERYSET
    # -----------------------------
    def get_queryset(self):
        return Supplier.objects.filter(is_active=True)

    # -----------------------------
    # SERIALIZERS POR ACCIÓN
    # -----------------------------
    def get_serializer_class(self):
        mapping = {
            "list": SupplierListSerializer,
            "retrieve": SupplierDetailSerializer,
            "create": SupplierCreateSerializer,
            "update": SupplierCreateSerializer,
            "partial_update": SupplierCreateSerializer,
        }
        return mapping.get(self.action, SupplierListSerializer)

    # -----------------------------
    # LIST
    # -----------------------------
    @extend_schema(
        summary="List suppliers",
        responses=message_response_schema(SupplierListSerializer(many=True)),
        tags=["Suppliers"],
    )
    def list(self, request, *args, **kwargs):
        """
        Lista proveedores activos con paginación.

        - Aplica filtros y paginación DRF
        - Serializa resultados con SupplierListSerializer
        - Envuelve respuesta en MessageResponse
        - Agrega header X-Total-Count para frontend
        """
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
        else:
            serializer = self.get_serializer(queryset, many=True)
            response = Response(serializer.data)
        
        wrapped = MessageResponse(
            data=response.data,
            message="Suppliers retrieved successfully",
            status=status.HTTP_200_OK
        )

        count = self.paginator.count if page is not None else queryset.count()
        wrapped["X-Total-Count"] = count
        wrapped["Access-Control-Expose-Headers"] = "X-Total-Count"
        return wrapped

    # -----------------------------
    # CREATE
    # -----------------------------
    @extend_schema(
        summary="Create new supplier",
        description="Creates a supplier with optional addresses and regimens.",
        request=SupplierCreateSerializer,
        responses=message_response_schema(SupplierDetailSerializer()),
        tags=["Suppliers"],
    )
    def create(self, request, *args, **kwargs):
        """
        Crea un proveedor completo.

        - Valida datos con SupplierCreateSerializer
        - Delega lógica al SupplierService
        - Retorna proveedor creado con estructura estándar
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = SupplierService()

        supplier = service.create_supplier(
            supplier_data=serializer.validated_data,
            addresses_data=serializer.validated_data.get("addresses", []),
            regimens_data=serializer.validated_data.get("regimens", []),
        )

        return MessageResponse(
            data=SupplierDetailSerializer(supplier).data,
            message="Supplier created successfully",
            status=status.HTTP_201_CREATED
        )
        
    # -----------------------------
    # UPDATE
    # -----------------------------
    @extend_schema(
        summary="Update supplie with document number",
        request=SupplierCreateSerializer,
        responses=SupplierDetailSerializer,
        tags=["Suppliers"],
    )
    def update(self, request, *args, **kwargs):
        """
        Actualiza un proveedor existente.

        - Valida datos de entrada
        - Actualiza instancia
        - Retorna proveedor actualizado
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return MessageResponse(
            data=SupplierDetailSerializer(instance).data,
            message="Supplier updated successfully",
            status=status.HTTP_200_OK
        )

    # -----------------------------
    # PARTIAL UPDATE
    # -----------------------------
    @extend_schema(
        summary="Partial update supplier with document number",
        request=SupplierCreateSerializer,
        responses=SupplierDetailSerializer,
        tags=["Suppliers"],
    )
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return MessageResponse(
            data=SupplierDetailSerializer(instance).data,
            message="Supplier updated successfully",
            status=status.HTTP_200_OK
        )

    # -----------------------------
    # DELETE (SOFT DELETE)
    # -----------------------------
    @extend_schema(
        summary="Delete supplier with document number",
        description="Soft delete supplier (is_active=False)",
        parameters=[
            OpenApiParameter(
                name="document_number",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.PATH,
            )
        ],
        responses={204: None},
        tags=["Suppliers"],
    )
    def destroy(self, request, *args, **kwargs):
        """
        Realiza soft delete de proveedor.

        - Marca is_active=False
        - No elimina físicamente el registro
        - Retorna confirmación
        """
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        
        return MessageResponse(
            data=None,
            message="Supplier deleted successfully",
            status=status.HTTP_200_OK
        )
       