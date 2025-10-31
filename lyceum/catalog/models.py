__all__ = ['Category', 'Tag', 'Item', 'ItemImages', 'MainImage']


from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Prefetch
from django.db.models.functions import Now
from django_ckeditor_5.fields import CKEditor5Field
from sorl.thumbnail import get_thumbnail, ImageField

from catalog.validators import ValidateMustContain
from core.models import (
    ImageAbstractModel,
    IsPublishedAbstractModel,
    NameAbstractModel,
    SlugAndNormAbstractModel,
)


class Category(
    IsPublishedAbstractModel,
    NameAbstractModel,
    SlugAndNormAbstractModel,
):
    weight = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(1, message='Вес должен быть больше 0.'),
            MaxValueValidator(32767, message='Вес не может превышать 32767.'),
        ],
        verbose_name='вес',
        help_text='Тут хотелось бы видеть вес',
    )

    class Meta:
        db_table = 'catalog_category'
        verbose_name = 'категория'
        verbose_name_plural = 'категории'


class Tag(
    IsPublishedAbstractModel,
    NameAbstractModel,
    SlugAndNormAbstractModel,
):
    class Meta:
        db_table = 'catalog_tag'
        verbose_name = 'тег'
        verbose_name_plural = 'теги'


class ItemManager(models.Manager):
    def on_main(self):
        queryset = self.get_queryset()
        return (
            queryset.filter(
                is_published=True,
                category__is_published=True,
                is_on_main=True,
            )
            .select_related('category', 'main_image')
            .prefetch_related(
                Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                'id',
                'name',
                'text',
                'price',
                'category__name',
                'main_image__image',
            )
        )

    def published(self):
        queryset = self.get_queryset()
        return (
            queryset.filter(is_published=True, category__is_published=True)
            .select_related('category')
            .prefetch_related(
                Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only('name', 'text', 'price', 'category__name')
        )


class Item(IsPublishedAbstractModel, NameAbstractModel):
    text = CKEditor5Field(
        config_name='default',
        validators=[
            ValidateMustContain('превосходно', 'роскошно'),
        ],
        verbose_name='текст',
        help_text='Текст должен содержать слово превосходно или роскошно.',
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='items',
        related_query_name='item',
        verbose_name='категория',
        help_text='Выберите подходящую категорию для товара',
    )

    tags = models.ManyToManyField(
        Tag,
        related_name='items',
        related_query_name='item',
        verbose_name='теги',
        blank=True,
        help_text='Выберите теги для товара',
    )

    is_on_main = models.BooleanField(
        default=False,
        verbose_name='на главной странице',
        help_text='должен ли товар отображаться на главной',
    )

    price = models.DecimalField(
        default=0,
        max_digits=10,
        decimal_places=2,
        verbose_name='цена',
        help_text='Введите цену товара',
    )

    created_time = models.DateTimeField(
        auto_now_add=True,
        db_default=Now(),
        verbose_name='дата создания',
    )

    updated_time = models.DateTimeField(
        auto_now=True,
        db_default=Now(),
        verbose_name='дата изменения',
    )

    objects = ItemManager()

    class Meta:
        db_table = 'catalog_item'
        verbose_name = 'товар'
        verbose_name_plural = 'товары'


class MainImage(ImageAbstractModel):
    item = models.OneToOneField(
        Item,
        on_delete=models.CASCADE,
        related_name='main_image',
        related_query_name='main_image',
        verbose_name='товар',
    )

    image = ImageField(
        upload_to='items/main/',
        verbose_name='главная картинка',
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = 'главная картинка'
        verbose_name_plural = 'главные картинки'

    def get_thumbnail_300(self):
        if self.image:
            thumb = get_thumbnail(
                self.image,
                '300x300',
                crop='center',
                quality=85,
            )
            return thumb.url
        return None


class ItemImages(ImageAbstractModel):
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='images',
        related_query_name='image',
    )

    image = ImageField(upload_to='items/gallery/', verbose_name='изображение')

    class Meta:
        verbose_name = 'ещё изображение'
        verbose_name_plural = 'ещё изображения'
