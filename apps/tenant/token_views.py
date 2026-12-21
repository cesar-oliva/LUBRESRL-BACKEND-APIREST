from rest_framework_simplejwt.views import TokenObtainPairView

from apps.tenant.throttles import (
    LoginIPRateThrottle,
    LoginUsernameRateThrottle,
)
from apps.tenant.token_serializers import TenantTokenObtainPairSerializer


class TenantTokenObtainPairView(TokenObtainPairView):
    serializer_class = TenantTokenObtainPairSerializer
    throttle_classes = [LoginIPRateThrottle, LoginUsernameRateThrottle]
