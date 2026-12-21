from django.contrib import admin
from django.urls import path, re_path, include
from django.views.static import serve
from config import settings
from django.shortcuts import redirect
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from apps.tenant.token_serializers import TenantTokenRefreshSerializer
from apps.tenant.token_views import TenantTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

schema_view = get_schema_view(
    openapi.Info(
        title="SARHA API",
        default_version="v1",
        description="Documentación de la API de RRHH y contratos",
        terms_of_service="https://www.lubresrl.com/terms/",
        contact=openapi.Contact(email="soporte@lubresrl.com"),
        license=openapi.License(name="MIT"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path("", lambda request: redirect("/admin/", permanent=False)),
    path("admin/", admin.site.urls),
    # Api
    path("api/common/", include("common.routers")),
    path("api/tenant/", include("tenant.urls")),
    path("api/rrhh/", include("rrhh.urls")),
    path("api/enterprise/", include("enterprise.urls")),
    path(
        "api/token/",
        TenantTokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path(
        "api/token/refresh/",
        TokenRefreshView.as_view(
            serializer_class=TenantTokenRefreshSerializer
        ),
        name="token_refresh",
    ),
    # Media
    re_path(
        r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}
    ),
    # Documentación Swagger / Redoc
    re_path(
        r"^swagger(?P<format>\.json|\.yaml)$",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path(
        "redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema")),
]




