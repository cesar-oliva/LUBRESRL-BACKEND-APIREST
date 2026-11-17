import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

from apps.quality.models import (
    CorrectiveAction,
    FindingType,
    NonConformity,
    NonConformityHistory,
)


def before_scenario(context, scenario):
    NonConformityHistory.objects.all().delete()
    CorrectiveAction.objects.all().delete()
    NonConformity.objects.all().delete()
    FindingType.objects.all().delete()
