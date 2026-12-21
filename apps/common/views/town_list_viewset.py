from rest_framework.viewsets import ReadOnlyModelViewSet
from apps.common.models.town_model import Town
from apps.common.serializers.town_serializer import TownSerializer
from apps.common.services.common_model_service import TownService
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class TownViewSet(ReadOnlyModelViewSet):
    queryset = Town.objects.select_related("city__state__country").all()
    serializer_class = TownSerializer

    def get_queryset(self):
        return TownService(getCurrentTenant()).queryset()