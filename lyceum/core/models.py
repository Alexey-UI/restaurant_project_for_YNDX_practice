from django.db import models


class IsPublishedAbstractModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name="опубликовано",
    )

    class Meta:
        abstract = True
