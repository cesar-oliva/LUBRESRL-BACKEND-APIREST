from django.db import models
from apps.report.abstracts.report_base_abstract import AbstractReport


class AnalysisLaboratoryReport(AbstractReport):

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f" - {self.approval}"
