from django.contrib import admin
from django.urls import path, re_path, include
from django.views.static import serve
from config import settings

from apps.tenant.admin.admin_dispatcher import tenant_admin_dispatcher
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # ✅ Admin global (core)
    path('admin/', admin.site.urls),

    # ✅ Admin para tenants usando dispatcher
    re_path(r'^(?P<tenant>[\w-]+)/admin/(?P<path>.*)$', tenant_admin_dispatcher),
    re_path(r'^(?P<tenant>[\w-]+)/admin/?$', tenant_admin_dispatcher),

    # ✅ APIs de cada tenant
    path('<tenant>/', include([
        path('api/setting/', include('common.urls')),
        path('api/tenant/', include('tenant.urls')),
        path('api/rrhh/', include('rrhh.urls')),
        path('api/sma/', include('sma.urls')),
        path('api/training/', include('training.urls')),
    ])),

    # ✅ JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ✅ Media
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

