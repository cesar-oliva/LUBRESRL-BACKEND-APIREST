from django.test import TestCase
from unittest.mock import patch, MagicMock
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis

class LaboratoryAnalysisModelTest(TestCase):

    @patch('apps.sma.models.laboratory_analysis_model.LaboratoryAnalysis.objects.create')
    def test_creation_mock(self, mock_create):
        mock_analysis = MagicMock(spec=LaboratoryAnalysis)
        mock_analysis.description = "bacteorologico"
        mock_create.return_value = mock_analysis

        analysis = LaboratoryAnalysis.objects.create(description="bacteorologico")
        self.assertEqual(analysis.description, "bacteorologico")
        mock_create.assert_called_once_with(description="bacteorologico")

    def test_str_method(self):
        analysis = LaboratoryAnalysis(description="bacteorologico")
        self.assertEqual(str(analysis), "bacteorologico")

    @patch('apps.sma.models.laboratory_analysis_model.LaboratoryAnalysis.objects.create')
    def test_unique_description_mock(self, mock_create):
        mock_create.side_effect = [
            MagicMock(description="bacteorologico"),  
            Exception("Duplicated description")       
        ]

        # Primer create: no falla
        first = LaboratoryAnalysis.objects.create(description="bacteorologico")
        self.assertEqual(first.description, "bacteorologico")

        # Segundo create: lanza excepción
        with self.assertRaises(Exception):
            LaboratoryAnalysis.objects.create(description="bacteorologico")