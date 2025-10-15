from catalog.validators import slug_validator
from django.db import models


class IsPublishedAbstractModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name="Опубликовано",
    )

    class Meta:
        abstract = True


class SlugAbstractModel(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название")

    slug = models.CharField(
        max_length=200,
        unique=True,
        validators=[slug_validator],
        verbose_name="Слаг",
        help_text="Введите уникальный идентификатор",
    )

    class Meta:
        abstract = True
