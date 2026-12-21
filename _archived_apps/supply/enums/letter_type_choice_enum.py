from django.db import models

class LetterTypeChoice(models.TextChoices):
    LETTER_A = "A", "Letra A"
    LETTER_B = "B", "Letra B"
    LETTER_C = "C", "Letra C"
