from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from config import settings
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.tenant.admin.dispatcher import tenant_admin_dispatcher

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin global (tenant admin o default)
    
    # Admin para tenant dinámico
    re_path(r'^(?P<tenant_slug>[\w-]+)/admin/(?P<path>.*)$', tenant_admin_dispatcher),

    # APIs y demás rutas con tenant slug
    path('<str:tenant_slug>/', include([
        path('api/setting/', include('common.urls')),
        path('api/tenant/', include('tenant.urls')),
        path('api/rrhh/', include('rrhh.urls')),
        path('api/sma/', include('sma.urls')),
        path('api/training/', include('training.urls')),
    ])),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Media files
    re_path(r'media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]



