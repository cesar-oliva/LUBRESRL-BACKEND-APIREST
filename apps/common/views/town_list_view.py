from rest_framework.viewsets import ReadOnlyModelViewSet
from apps.common.models.town_model import Town
from apps.common.serializers.town_serializer import TownSerializer

class TownViewSet(ReadOnlyModelViewSet):
    queryset = Town.objects.select_related("city__state").all()
    serializer_class = TownSerializer