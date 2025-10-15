import re

from django.core.validators import RegexValidator
from django.forms import ValidationError


luxury_re = re.compile(r"\b(превосходно|роскошно)\b", flags=re.I)


def necessary_words_validator(text):
    if not luxury_re.search(text):
        raise ValidationError(
            "Текст должен содержать слово превосходно или роскошно.",
        )


slug_validator = RegexValidator(
    regex=r"^[a-zA-Z0-9_-]+$",
    message="Слаг может содержать только буквы латиницы, цифры, - и _.",
)
