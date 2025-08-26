from django.db import models

class LetterTypeChoice(models.TextChoices):
    LETTER_A = "A", "A"
    LETTER_B = "B", "B"
    LETTER_C = "C", "C"
