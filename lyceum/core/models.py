__all__ = [
    'NameAbstractModel',
    'IsPublishedAbstractModel',
    'SlugAndNormAbstractModel',
]

from django.db import models
from django.forms import ValidationError
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail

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
        item_name = getattr(self.item, 'name', '-')
        if len(item_name) > 20:
            item_name = item_name[:22] + '...'
        return f'Изображение для {item_name}'

    def save(self, *args, **kwargs):
        if not self.normalized_name or not self.pk:
            base_normalized = normalize_name(self.name)
            self.normalized_name = base_normalized

            counter = 1
            while (
                self.__class__.objects.filter(
                    normalized_name=self.normalized_name
                )
                .exclude(pk=self.pk)
                .exists()
            ):
                self.normalized_name = f'{base_normalized}_{counter}'
                counter += 1
        super().save(*args, **kwargs)


class ImageAbstractModel(models.Model):
    class Meta:
        abstract = True

    def __str__(self):
        return f'Изображение для {self.item.name}'

    def preview(self):
        if self.image:
            thumb = get_thumbnail(
                self.image,
                '100x100',
                crop='center',
                quality=80,
            )
            return mark_safe(
                f"<img src='{thumb.url}' width='100' height='100' />",
            )
        return '—'

    preview.short_description = 'Превью'
