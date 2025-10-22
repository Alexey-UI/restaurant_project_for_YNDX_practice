from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from sorl.thumbnail import ImageField

from catalog.validators import ValidateMustContain
from core.models import (
    IsPublishedAbstractModel,
    NameAbstractModel,
    SlugAndNormAbstarctModel,
)


class Category(
    IsPublishedAbstractModel, NameAbstractModel, SlugAndNormAbstarctModel
):
    weight = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(1, message="Вес должен быть больше 0."),
            MaxValueValidator(32767, message="Вес не может превышать 32767."),
        ],
        verbose_name="вес",
        help_text="Тут хотелось бы видеть вес",
    )

    class Meta:
        db_table = "catalog_category"
        verbose_name = "категория"
        verbose_name_plural = "категории"


class Tag(
    IsPublishedAbstractModel, NameAbstractModel, SlugAndNormAbstarctModel
):
    class Meta:
        db_table = "catalog_tag"
        verbose_name = "тег"
        verbose_name_plural = "теги"


class Item(IsPublishedAbstractModel, NameAbstractModel):
    text = models.TextField(
        validators=[
            ValidateMustContain("превосходно", "роскошно"),
        ],
        verbose_name="текст",
        help_text="Текст должен содержать слово превосходно или роскошно.",
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="категория",
        help_text="Выберите подходящую категорию для товара",
    )

    tags = models.ManyToManyField(
        Tag,
        related_name="items",
        verbose_name="теги",
        blank=True,
        help_text="Выберите теги для товара",
    )

    main_image = ImageField(
        upload_to="items/main/",
        verbose_name="главная картинка",
        blank=True,
        null=True,
    )

    class Meta:
        db_table = "catalog_item"
        verbose_name = "товар"
        verbose_name_plural = "товары"


class ItemImages(models.Model):
    item = models.ForeignKey(
        Item, on_delete=models.CASCADE, related_name="images"
    )

    image = ImageField(upload_to="items/gallery/", verbose_name="изображение")

    def __str__(self):
        return f"Изображение для {self.item.name}"

    class Meta:
        verbose_name = "ещё изображение"
        verbose_name_plural = "ещё изображения"
