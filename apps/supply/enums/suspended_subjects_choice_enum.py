from django.db import models

class SuspendedSubjectsChoice(models.IntegerChoices):
    NONE = 0, "NINGUNO"
    ARTICLE_40_A = 1, "ARTÍCULO 40 - INCISO A"
    ARTICLE_40_B = 2, "ARTÍCULO 40 - INCISO B"