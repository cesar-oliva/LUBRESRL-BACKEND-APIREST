from types import SimpleNamespace
from unittest.mock import Mock

from django.test import SimpleTestCase

from apps.rrhh.models.employee_model import Employee
from apps.rrhh.permissions import EmployeeModelPermissions


class EmployeeModelPermissionsTests(SimpleTestCase):
    def setUp(self):
        self.permission = EmployeeModelPermissions()
        self.view = SimpleNamespace(
            get_queryset=Mock(return_value=Employee.objects.none())
        )

    def test_read_requires_view_employee_permission(self):
        user = SimpleNamespace(
            is_authenticated=True,
            has_perms=Mock(return_value=False),
        )
        request = SimpleNamespace(method="GET", user=user)

        self.assertFalse(self.permission.has_permission(request, self.view))
        user.has_perms.assert_called_once_with(["rrhh.view_employee"])

    def test_read_is_allowed_with_view_employee_permission(self):
        user = SimpleNamespace(
            is_authenticated=True,
            has_perms=Mock(return_value=True),
        )
        request = SimpleNamespace(method="GET", user=user)

        self.assertTrue(self.permission.has_permission(request, self.view))
