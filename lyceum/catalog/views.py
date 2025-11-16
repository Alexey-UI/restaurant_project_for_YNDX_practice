__all__ = ()

from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render
from django.views.generic import DetailView, ListView

from catalog.models import Item, ItemImages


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
