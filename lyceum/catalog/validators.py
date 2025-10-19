import re

# from django.core.validators import RegexValidator
from django.forms import ValidationError


class ValidateMustContain:
    def __init__(self, *required_words):
        self.required_words = required_words
        self.luxury_regex = re.compile(
            r"(?<![\wа-яА-ЯёЁ])("
            + "|".join(required_words)
            + r")(?![\wа-яА-ЯёЁ])",
            flags=re.I,
        )

    def __call__(self, text):
        if not self.luxury_regex.search(text):
            musthave_words = ",".join(self.required_words)
            raise ValidationError(
                f"Необходимо хотя бы 1 слово из: {musthave_words}",
            )

    def deconstruct(self):
        return (
            f"{self.__class__.__module__}.{self.__class__.__name__}",
            self.required_words,
            {},
        )


# slug_validator = RegexValidator(
#     regex=r"^[a-zA-Z0-9_-]+$",
#     message="Слаг может содержать только буквы латиницы, цифры, - и _.",
# )

# luxury_re = re.compile(r"\b(превосходно|роскошно)\b", flags=re.I)


# def necessary_words_validator(text):
#     if not luxury_re.search(text):
#         raise ValidationError(
#             "Текст должен содержать слово превосходно или роскошно.",
#         )
