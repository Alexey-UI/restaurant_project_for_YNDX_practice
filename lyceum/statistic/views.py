__all__ = (
    'UserStatisticsView',
    'UserRatedItemsView',
    'ItemStatisticsView',
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg, Count, Max, Min, Prefetch
from django.views.generic import ListView, TemplateView

from catalog.models import Item, Tag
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

        item_tags = Tag.objects.only('name')

        return (
            Rating.objects.filter(user=self.request.user)
            .select_related('item')
            .prefetch_related(Prefetch('item__tags', queryset=item_tags))
            .order_by('-value', '-updated')
        )


class ItemStatisticsView(ListView):
    template_name = 'statistics/item_statistics.html'
    context_object_name = 'items_stats'
    paginate_by = 20

    def _get_items_with_ratings(self):
        return (
            Item.objects.filter(ratings__isnull=False)
            .annotate(
                avg_rating=Avg('ratings__value'),
                rating_count=Count('ratings'),
                max_rating=Max('ratings__value'),
                min_rating=Min('ratings__value'),
            )
            .distinct()
            .prefetch_related(
                Prefetch(
                    'ratings',
                    queryset=Rating.objects.select_related('user'),
                ),
            )
        )

    def _calculate_item_stats(self, item):
        if item.rating_count == 0:
            return None

        ratings = list(item.ratings.all())

        last_max_rating = max(
            (r for r in ratings if r.value == item.max_rating),
            key=lambda r: r.updated,
            default=None,
        )
        last_min_rating = max(
            (r for r in ratings if r.value == item.min_rating),
            key=lambda r: r.updated,
            default=None,
        )

        return {
            'item': item,
            'avg_rating': (
                round(item.avg_rating, 2) if item.avg_rating else None
            ),
            'rating_count': item.rating_count,
            'max_rating': item.max_rating,
            'min_rating': item.min_rating,
            'last_max_user': (
                last_max_rating.user if last_max_rating else None
            ),
            'last_min_user': (
                last_min_rating.user if last_min_rating else None
            ),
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
