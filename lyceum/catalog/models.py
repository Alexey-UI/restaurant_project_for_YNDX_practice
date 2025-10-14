from catalog.validators import necessary_words_validator
from core.models import IsPublishedAbstractModel, SlugAbstractModel
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class CatalogCategory(IsPublishedAbstractModel, SlugAbstractModel):
    weight = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(1, message="Вес должен быть больше 0."),
            MaxValueValidator(32767, message="Вес не может превышать 32767."),
        ],
        verbose_name="Вес",
        help_text="Тут хотелось бы видеть вес",
    )

    class Meta:  # type: ignore[override]
        db_table = "catalog_category"
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class CatalogTag(IsPublishedAbstractModel, SlugAbstractModel):
    class Meta:  # type: ignore[override]
        db_table = "catalog_tag"
        verbose_name = "Тег"
        verbose_name_plural = "Теги"


class CatalogItem(IsPublishedAbstractModel):
    name = models.CharField(
        max_length=150,
        verbose_name="Название",
        help_text="Введите название тега",
    )
    text = models.TextField(
        validators=[necessary_words_validator],
        verbose_name="Описание",
        help_text="Текст должен содержать слово превосходно или роскошно.",
    )

    category = models.ForeignKey(
        CatalogCategory,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="Категория",
        help_text="Выберите подходящую категорию для товара",
    )

    tags = models.ManyToManyField(
        CatalogTag,
        related_name="items",
        verbose_name="Теги",
        blank=True,
        help_text="Выберите теги для товара",
    )

    class Meta:  # type: ignore[override]
        db_table = "catalog_item"
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
