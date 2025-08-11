from django.test import TestCase
import pytest
from django.db import connections
from unittest.mock import patch, MagicMock
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis

# Usando Dummy


class DummyLaboratoryAnalysis:
    def __init__(self, description):
        self.description = description

    def __str__(self):
        return self.description


@pytest.mark.parametrize(
    "descriptions",
    [
        ["bacteorologico", "fisico quimico", "dbo dqo hidrocarburos"],
    ],
)
def test_creation_of_multiple_laboratory_analysis(descriptions):
    laboratory_analysis = [
        DummyLaboratoryAnalysis(desc) for desc in descriptions
    ]
    assert len(laboratory_analysis) == 3


def test_str_method_laboratory_analysis():
    obj = DummyLaboratoryAnalysis(description="bacteorologico")
    assert str(obj) == "bacteorologico"


# Usando base de datos
""" @pytest.mark.django_db
def test_creation_of_laboratory_analysis_db():
    print(connections.databases)
    laboratory_analysis = LaboratoryAnalysis.objects.using("intrasrl").create(
        description = "bacteorologico"
    )
    assert laboratory_analysis.description == "bacteorologico" """

# Usando mock


class LaboratoryAnalysisModelTest(TestCase):
    @patch(
        "apps.sma.models.laboratory_analysis_model.LaboratoryAnalysis.objects.create"
    )
    def test_creation_mock(self, mock_create):
        mock_analysis = MagicMock(spec=LaboratoryAnalysis)
        mock_analysis.description = "bacteorologico"
        mock_create.return_value = mock_analysis

        analysis = LaboratoryAnalysis.objects.create(
            description="bacteorologico"
        )
        self.assertEqual(analysis.description, "bacteorologico")
        mock_create.assert_called_once_with(description="bacteorologico")

    def test_str_method(self):
        analysis = LaboratoryAnalysis(description="bacteorologico")
        self.assertEqual(str(analysis), "bacteorologico")

    @patch(
        "apps.sma.models.laboratory_analysis_model.LaboratoryAnalysis.objects.create"
    )
    def test_unique_description_mock(self, mock_create):
        mock_create.side_effect = [
            MagicMock(description="bacteorologico"),
            Exception("Duplicated description"),
        ]

        # Primer create: no falla
        first = LaboratoryAnalysis.objects.create(description="bacteorologico")
        self.assertEqual(first.description, "bacteorologico")

        # Segundo create: lanza excepción
        with self.assertRaises(Exception):
            LaboratoryAnalysis.objects.create(description="bacteorologico")
