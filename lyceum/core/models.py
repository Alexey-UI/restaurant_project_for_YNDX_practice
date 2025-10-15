from django.db import models

from catalog.validators import slug_validator


class IsPublishedAbstractModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name="опубликовано",
    )

    class Meta:
        abstract = True


class SlugAbstractModel(models.Model):
    name = models.CharField(max_length=150, verbose_name="название")

    slug = models.CharField(
        max_length=200,
        unique=True,
        validators=[slug_validator],
        verbose_name="слаг",
        help_text="Введите уникальный идентификатор",
    )

    class Meta:
        abstract = True
