__all__ = (
    "UserStatisticsView",
    "UserRatedItemsView",
    "ItemStatisticsView",
)
from django.db.models import Avg, Count, Max, Min
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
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

    def get_queryset(self):
        items_with_ratings = Item.objects.filter(
            ratings__isnull=False,
        ).distinct()

        items_stats = []

        for item in items_with_ratings:
            ratings = item.ratings.all()

            if not ratings.exists():
                continue

            avg_rating = ratings.aggregate(avg=Avg('value'))['avg']
            rating_count = ratings.count()
            max_rating = ratings.aggregate(max=Max('value'))['max']
            min_rating = ratings.aggregate(min=Min('value'))['min']

            last_max_rating = (
                ratings.filter(value=max_rating).order_by('-updated').first()
            )
            last_min_rating = (
                ratings.filter(value=min_rating).order_by('-updated').first()
            )

            items_stats.append(
                {
                    'item': item,
                    'avg_rating': round(avg_rating, 2) if avg_rating else None,
                    'rating_count': rating_count,
                    'max_rating': max_rating,
                    'min_rating': min_rating,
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
                },
            )

        items_stats.sort(key=lambda x: x['avg_rating'] or 0, reverse=True)
        return items_stats
