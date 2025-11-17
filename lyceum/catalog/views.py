__all__ = ()

from django.db.models import Avg, Count
from django.views.generic import DetailView, ListView

from catalog.models import Item
from rating.forms import RatingForm
from rating.models import Rating


class ItemListBaseView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'
    queryset = Item.objects.published().order_by('category__name', 'name')
    page_title = None

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.page_title:
            context['page_title'] = self.page_title

        return context


class ItemListView(ItemListBaseView):
    pass


class NewItemsView(ItemListBaseView):
    page_title = 'Новинки'

    def get_queryset(self):
        return Item.objects.new_items()


class FridayItemsView(ItemListBaseView):
    page_title = 'Пятница'

    def get_queryset(self):
        return Item.objects.friday_items()


class UnverifiedItemsView(ItemListBaseView):
    page_title = 'Непроверенное'

    def get_queryset(self):
        return Item.objects.unverified()


class ItemDetailView(DetailView):
    model = Item
    template_name = 'catalog/item.html'
    context_object_name = 'item'
    pk_url_kwarg = 'item_id'

    def get_queryset(self):
        return Item.objects.for_detail()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item = context.get('item')

        agg = item.ratings.aggregate(avg=Avg('value'), cnt=Count('pk'))
        avg = agg['avg'] or 0
        cnt = agg['cnt'] or 0
        context['rating_avg'] = round(avg, 2) if cnt else None
        context['rating_count'] = cnt

        user = self.request.user
        if user.is_authenticated:
            try:
                user_rating = item.ratings.get(user=user)
                initial = {'value': user_rating.value}
            except Rating.DoesNotExist:
                user_rating = None
                initial = {}

            context['user_rating'] = user_rating
            context['rating_form'] = RatingForm(initial=initial)
        else:
            context['user_rating'] = None
            context['rating_form'] = None

        return context
