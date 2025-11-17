from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from catalog.models import Item


class Rating(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='ratings',
    )
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='ratings',
    )
    value = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='оценка',
        help_text='Оценка от 1 до 5',
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'rating_rating'
        verbose_name = 'оценка'
        verbose_name_plural = 'оценки'
        ordering = ('-updated',)
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'item'],
                name='unique_user_item_rating',
            ),
        ]
        indexes = [
            models.Index(fields=['user', 'item']),
        ]

    def __str__(self):
        return f'{self.user} -> {self.item}: {self.value}'
