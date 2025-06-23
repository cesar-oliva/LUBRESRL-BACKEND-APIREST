
from django.contrib import admin
from django.urls import path, re_path, include
from django.views.static import serve
from django.conf.urls.static import static
from config import settings
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.shortcuts import redirect
from tenant.admin.admin_sites import tenant_admin_site


urlpatterns = [
    path('admin/', admin.site.urls),
    path('<str:tenant_db>/admin/', tenant_admin_site.urls,name='tenant_admin'),
    path('<str:tenant_db>/api/setting/', include('common.urls')),
    path('<str:tenant_db>/api/tenant/', include('tenant.urls')),
    path('<str:tenant_db>/api/rrhh/', include('rrhh.urls')),
    path('<str:tenant_db>/api/sma/', include('sma.urls')),
    path('<str:tenant_db>/api/training/', include('training.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    re_path(r'media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
