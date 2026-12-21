from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.contenttypes.models import ContentType
from django.db import connections
from django.http import HttpResponse
from django.test import RequestFactory, override_settings

from apps.tenant.middlewares.tenant_context_middleware import (
    TenantContextMiddleware,
)
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import getCurrentTenant


@override_settings(ALLOWED_HOSTS=[".localhost"])
def test_tenant_requests_use_separate_databases(django_db_blocker):
    databases = {
        alias: {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
        for alias in ("default", "tenant_a", "tenant_b")
    }

    with django_db_blocker.unblock():
        original_databases = connections.databases.copy()
        connections.close_all()
        connections.databases.update(
            connections.configure_settings(databases)
        )
        try:
            for alias in ("tenant_a", "tenant_b"):
                with connections[alias].schema_editor() as schema_editor:
                    schema_editor.create_model(ContentType)

            with patch.object(Tenant.objects, "using") as using:
                tenant_aliases = {
                    "tenant-a": "tenant_a",
                    "tenant-b": "tenant_b",
                }
                using.return_value.get.side_effect = lambda db_alias: (
                    SimpleNamespace(db_alias=tenant_aliases[db_alias])
                )

                def create_tenant_record(request):
                    assert getCurrentTenant() == request.tenant_db
                    assert not ContentType.objects.filter(
                        app_label="isolation_probe"
                    ).exists()
                    ContentType.objects.create(
                        app_label="isolation_probe",
                        model=request.tenant_db,
                    )
                    return HttpResponse("ok")

                middleware = TenantContextMiddleware(create_tenant_record)
                request_factory = RequestFactory()

                for host_alias, alias in (
                    ("tenant-a", "tenant_a"),
                    ("tenant-b", "tenant_b"),
                ):
                    response = middleware(
                        request_factory.get(
                            "/",
                            HTTP_HOST=f"{host_alias}.localhost",
                        )
                    )
                    assert response.status_code == 200
                    assert getCurrentTenant() == "default"

            for alias in ("tenant_a", "tenant_b"):
                records = ContentType.objects.using(alias).filter(
                    app_label="isolation_probe"
                )
                assert list(records.values_list("model", flat=True)) == [
                    alias
                ]
        finally:
            connections.close_all()
            connections.databases.clear()
            connections.databases.update(original_databases)
