from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from catalog.models import Item


class RatingManager(models.Manager):
    def user_statistics(self, user):
        """Статистика по пользователю"""
        user_ratings = self.filter(user=user)

        if not user_ratings.exists():
            return None

        # Самый лучший товар (последний из лучших)
        best_rating = user_ratings.order_by('-value', '-updated').first()

        # Самый худший товар (последний из худших)
        worst_rating = user_ratings.order_by('value', '-updated').first()

        # Общая статистика
        stats = user_ratings.aggregate(
            total_ratings=models.Count('id'), avg_rating=models.Avg('value')
        )

        return {
            'best_item': best_rating.item if best_rating else None,
            'best_rating_value': best_rating.value if best_rating else None,
            'best_rated_at': best_rating.updated if best_rating else None,
            'worst_item': worst_rating.item if worst_rating else None,
            'worst_rating_value': worst_rating.value if worst_rating else None,
            'worst_rated_at': worst_rating.updated if worst_rating else None,
            'total_ratings': stats['total_ratings'],
            'average_rating': (
                round(stats['avg_rating'], 2) if stats['avg_rating'] else None
            ),
        }


class Rating(models.Model):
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
