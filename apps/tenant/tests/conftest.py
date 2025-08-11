import pytest
from django.db import connections
from django.test.utils import setup_databases
from apps.tenant.utils.tenant_context_util import setCurrentTenant


@pytest.fixture(scope="session")
def create_test_databases():
    for tenant in ["intrasrl", "lubresrl"]:
        setCurrentTenant(tenant)
        db_alias = connections[tenant].alias
        with connections[db_alias].cursor() as cursor:
            cursor.execute(f"CREATE DATABASE {db_alias}_test")

    setup_databases()

    yield

    for tenant in ["intrasrl", "lubresrl"]:
        setCurrentTenant(tenant)
        db_alias = connections[tenant].alias
        with connections[db_alias].cursor() as cursor:
            cursor.execute(f"DROP DATABASE {db_alias}_test")


@pytest.fixture(scope="function")
def intrasrl_db(create_test_databases):
    setCurrentTenant("intrasrl")
    yield
    connections.close_all()


@pytest.fixture(scope="function")
def lubresrl_db(create_test_databases):
    setCurrentTenant("lubresrl")
    yield
    connections.close_all()
