__all__ = [
    'NameAbstractModel',
    'IsPublishedAbstractModel',
    'SlugAndNormAbstractModel',
]

from django.db import models
from django.forms import ValidationError

from catalog.normalize_util import normalize_name


class NameAbstractModel(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='название',
        help_text='Введите название товара',
        unique=True,
    )

    class Meta:
        abstract = True


class IsPublishedAbstractModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name='опубликовано',
        help_text='отметьте статус',
    )

    class Meta:
        abstract = True


class SlugAndNormAbstractModel(models.Model):
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name='слаг',
        help_text=(
            'Введите уникальный идентификатор '
            '(только латинские буквы, цифры, дефис и подчёркивание)'
        ),
    )

    normalized_name = models.CharField(
        max_length=150,
        verbose_name='уникальное название',
        unique=True,
        editable=False,
    )

    class Meta:
        abstract = True
        ordering = ('name',)

    def clean(self):
        super().clean()
        self.normalized_name = normalize_name(self.name)

        possible_matches = self.__class__.objects.filter(
            normalized_name=self.normalized_name,
        )

        if self.pk:
            possible_matches = possible_matches.exclude(pk=self.pk)

        if possible_matches.exists():
            raise ValidationError(
                f'{self.normalized_name}: Уже есть такое имя',
            )

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):

        if kwargs.get('raw', False):
            super(models.Model, self).save(*args, **kwargs)
            return

        self.normalized_name = normalize_name(self.name)
        super().save(*args, **kwargs)
