__all__ = (
    'UserStatisticsView',
    'UserRatedItemsView',
    'ItemStatisticsView',
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg, Max, Min
from django.views.generic import ListView, TemplateView

from catalog.models import Item
from rating.models import Rating


class UserStatisticsView(LoginRequiredMixin, TemplateView):
    template_name = 'statistics/user_statistics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        user_stats = Rating.objects.user_statistics(user)
        context['user_stats'] = user_stats

        return context


class UserRatedItemsView(LoginRequiredMixin, ListView):
    template_name = 'statistics/user_rated_items.html'
    context_object_name = 'rated_items'

    def get_queryset(self):
        return (
            Rating.objects.filter(user=self.request.user)
            .select_related('item')
            .order_by('-value', '-updated')
        )


class ItemStatisticsView(ListView):
    template_name = 'statistics/item_statistics.html'
    context_object_name = 'items_stats'
    paginate_by = 20

    def _get_items_with_ratings(self):
        return Item.objects.filter(
            ratings__isnull=False,
        ).distinct()

    def _calculate_item_stats(self, item):
        ratings = item.ratings.all()

        if not ratings.exists():
            return None

        aggregates = ratings.aggregate(
            avg=Avg('value'),
            max=Max('value'),
            min=Min('value'),
        )

        last_max_rating = self._get_last_extreme_rating(
            ratings,
            aggregates['max'],
        )
        last_min_rating = self._get_last_extreme_rating(
            ratings,
            aggregates['min'],
        )

        return {
            'item': item,
            'avg_rating': (
                round(aggregates['avg'], 2) if aggregates['avg'] else None
            ),
            'rating_count': ratings.count(),
            'max_rating': aggregates['max'],
            'min_rating': aggregates['min'],
            'last_max_user': last_max_rating.user if last_max_rating else None,
            'last_min_user': last_min_rating.user if last_min_rating else None,
            'last_max_updated': (
                last_max_rating.updated if last_max_rating else None
            ),
            'last_min_updated': (
                last_min_rating.updated if last_min_rating else None
            ),
        }

    def _get_last_extreme_rating(self, ratings, extreme_value):
        return ratings.filter(value=extreme_value).order_by('-updated').first()

    def _build_items_stats_list(self, items_with_ratings):
        items_stats = []

        for item in items_with_ratings:
            item_stats = self._calculate_item_stats(item)
            if item_stats:
                items_stats.append(item_stats)

        items_stats.sort(key=lambda x: x['avg_rating'] or 0, reverse=True)
        return items_stats

    def get_queryset(self):
        items_with_ratings = self._get_items_with_ratings()
        return self._build_items_stats_list(items_with_ratings)
