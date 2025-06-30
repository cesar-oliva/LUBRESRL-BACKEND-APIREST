from django.contrib import admin
from django.urls import path, re_path, include
from django.views.static import serve
from config import settings
from django.shortcuts import redirect

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.tenant.admin.admin_sites import tenant_admin_site




urlpatterns = [
    path('', lambda request: redirect('/admin/', permanent=False)),
    path('admin/', admin.site.urls),

    # Admin tenant con namespace para evitar el error de reverse
    path('admin/', tenant_admin_site.urls, name='tenant_admin'),

    # Rutas API sin prefijo de tenant (usamos subdominio)
    path('api/setting/', include('common.urls')),
    path('api/tenant/', include('tenant.urls')),
    path('api/rrhh/', include('rrhh.urls')),
    path('api/sma/', include('sma.urls')),
    path('api/training/', include('training.urls')),

    # JWT auth
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Media
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

