from datetime import date

import pytest
from django.urls import reverse
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from rest_framework.test import APIClient

from apps.common.models.gender_model import Gender
from apps.enterprise.models.department_model import Department
from apps.rrhh.models.employee_model import Employee
from apps.quality.models import FindingType
from apps.quality.models import NonConformity


@pytest.fixture
def api_context(db, django_user_model):
    user = django_user_model.objects.create_user(
        username="quality-api", password="secret"
    )
    permission = Permission.objects.get(
        codename="add_nonconformity",
        content_type=ContentType.objects.get_for_model(NonConformity),
    )
    user.user_permissions.add(permission)
    gender = Gender.objects.create(description="No especificado")
    area = Department.objects.create(description="Operaciones")
    employee = Employee.objects.create(
        cuil="20987654321",
        dni="87654321",
        birth_date=date(1990, 1, 1),
        last_name="Area",
        first_name="Operaciones",
        gender=gender,
    )
    types = [
        FindingType.objects.create(code=code, name=name)
        for code, name in (
            (FindingType.Code.OBSERVATION, "Observación"),
            (FindingType.Code.COMPLAINT, "Reclamo"),
            (FindingType.Code.NON_CONFORMITY, "No conformidad"),
        )
    ]
    client = APIClient()
    client.force_authenticate(user=user)
    return client, area, employee, types


@pytest.mark.django_db
def test_register_supports_multiple_classifications_and_complaint_link(
    api_context,
):
    client, area, _, types = api_context
    url = reverse("quality-non-conformity-list")

    result = client.post(
        url,
        {
            "title": "Reclamo con incumplimiento",
            "description": "El servicio no cumplió el requisito acordado.",
            "detected_date": "2026-01-10",
            "process_area": area.pk,
            "finding_types": [types[0].pk, types[1].pk],
            "complaint_implies_non_conformity": True,
            "priority": "high",
            "risk_significant": True,
        },
        format="json",
    )

    assert result.status_code == 201
    assert types[2].pk in result.data["finding_types"]
    assert result.data["status"] == "registered"
    assert result.data["reference"].startswith("nc-2026-")
