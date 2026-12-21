from django.db import models

class SuspendedSubjectsChoice(models.IntegerChoices):
    NONE = 0, "Ninguno"
    ARTICLE_40_A = 1, "Artículo 40 - Inciso A"
    ARTICLE_40_B = 2, "Artículo 40 - Inciso B"