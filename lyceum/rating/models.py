from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from catalog.models import Item


class RatingManager(models.Manager):
    def _get_extreme_rating(self, user_ratings, order_by):
        return user_ratings.order_by(*order_by).first()

    def _calculate_basic_stats(self, user_ratings):
        return user_ratings.aggregate(
            total_ratings=models.Count('id'),
            avg_rating=models.Avg('value'),
        )

    def _build_rating_info(self, rating):
        if not rating:
            return {
                'item': None,
                'rating_value': None,
                'rated_at': None,
            }

        return {
            'item': rating.item,
            'rating_value': rating.value,
            'rated_at': rating.updated,
        }

    def user_statistics(self, user):
        user_ratings = (
            self.filter(user=user)
            .select_related('item')
        )

        if not user_ratings.exists():
            return None

        best_rating = self._get_extreme_rating(
            user_ratings,
            ['-value', '-updated'],
        )
        worst_rating = self._get_extreme_rating(
            user_ratings,
            ['value', '-updated'],
        )

        stats = self._calculate_basic_stats(user_ratings)
        best_info = self._build_rating_info(best_rating)
        worst_info = self._build_rating_info(worst_rating)

        return {
            'best_item': best_info['item'],
            'best_rating_value': best_info['rating_value'],
            'best_rated_at': best_info['rated_at'],
            'worst_item': worst_info['item'],
            'worst_rating_value': worst_info['rating_value'],
            'worst_rated_at': worst_info['rated_at'],
            'total_ratings': stats['total_ratings'],
            'average_rating': (
                round(stats['avg_rating'], 2) if stats['avg_rating'] else None
            ),
        }


class Rating(models.Model):
    class RatingValue(models.IntegerChoices):
        ONE = 1
        TWO = 2
        THREE = 3
        FOUR = 4
        FIVE = 5

    objects = RatingManager()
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
        choices=RatingValue.choices,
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
