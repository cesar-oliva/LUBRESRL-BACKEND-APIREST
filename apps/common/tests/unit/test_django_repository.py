from unittest.mock import Mock, patch

from apps.common.abstracts.repository_django_base_abstract import (
    DjangoRepository,
)
from apps.common.models.address_model import Address


def test_delete_deactivates_instance_using_explicit_database_alias() -> None:
    repository = DjangoRepository(Address, db_alias="tenant-a")
    instance = Mock()

    repository.delete(instance)

    assert instance.is_active is False
    instance.save.assert_called_once_with(
        using="tenant-a",
        update_fields=["is_active"],
    )


def test_queryset_uses_explicit_database_alias() -> None:
    repository = DjangoRepository(Address, db_alias="tenant-a")
    expected_queryset = Mock()

    with patch.object(Address, "objects") as manager:
        manager.using.return_value.all.return_value = expected_queryset

        assert repository.queryset() is expected_queryset

    manager.using.assert_called_once_with("tenant-a")
