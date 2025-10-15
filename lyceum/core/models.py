from django.db import models


class NameAbstractModel(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name="название",
        help_text="Введите название товара",
        unique=True,
    )

    class Meta:
        abstract = True


class IsPublishedAbstractModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name="опубликовано",
        help_text="отметьте статус",
    )

    class Meta:
        abstract = True
