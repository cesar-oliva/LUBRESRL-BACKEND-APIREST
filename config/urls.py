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
    path('<tenant>/admin/', tenant_admin_site.urls, name='tenant_admin'),

    # Rutas API dentro de tenant
    path('<tenant>/api/setting/', include('common.urls')),
    path('<tenant>/api/tenant/', include('tenant.urls')),
    path('<tenant>/api/rrhh/', include('rrhh.urls')),
    path('<tenant>/api/sma/', include('sma.urls')),
    path('<tenant>/api/training/', include('training.urls')),

    # JWT auth
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Media
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

