from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.forms import ValidationError

from catalog.normalize_util import normalize_name
from catalog.validators import ValidateMustContain
from core.models import IsPublishedAbstractModel, NameAbstractModel


class Category(IsPublishedAbstractModel, NameAbstractModel):
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name="слаг",
        help_text=(
            "Введите уникальный идентификатор "
            "(только латинские буквы, цифры, дефис и подчёркивание)"
        ),
    )

    normalized_name = models.CharField(
        max_length=150,
        verbose_name="уникальное название",
        unique=True,
        editable=False,
    )

    weight = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(1, message="Вес должен быть больше 0."),
            MaxValueValidator(32767, message="Вес не может превышать 32767."),
        ],
        verbose_name="вес",
        help_text="Тут хотелось бы видеть вес",
    )

    def clean(self):
        super().clean()
        self.normalized_name = normalize_name(self.name)
        possible_coincidences = Category.objects.filter(
            normalized_name=self.normalized_name,
        )

        if self.pk:
            possible_coincidences = possible_coincidences.exclude(pk=self.pk)

        if possible_coincidences.exists():
            raise ValidationError(f"{self.normalized_name}:Уже есть такое имя")

    def save(self, *args, **kwargs):
        self.normalized_name = normalize_name(self.name)
        super().save(*args, **kwargs)

    class Meta:
        db_table = "catalog_category"
        verbose_name = "категория"
        verbose_name_plural = "категории"


class Tag(IsPublishedAbstractModel, NameAbstractModel):
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name="слаг",
        help_text=(
            "Введите уникальный идентификатор "
            "(только латинские буквы, цифры, дефис и подчёркивание)"
        ),
    )

    normalized_name = models.CharField(
        max_length=150,
        verbose_name="уникальное название",
        unique=True,
        editable=False,
    )

    def clean(self):
        super().clean()
        self.normalized_name = normalize_name(self.name)
        possible_matches = Tag.objects.filter(
            normalized_name=self.normalized_name,
        )

        if self.pk:
            possible_matches = possible_matches.exclude(pk=self.pk)

        if possible_matches.exists():
            raise ValidationError(f"{self.normalized_name}:Уже есть такое имя")

    def save(self, *args, **kwargs):
        self.normalized_name = normalize_name(self.name)
        super().save(*args, **kwargs)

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

    class Meta:
        db_table = "catalog_item"
        verbose_name = "товар"
        verbose_name_plural = "товары"
