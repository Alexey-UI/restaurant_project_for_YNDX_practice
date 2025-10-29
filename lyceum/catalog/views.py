__all__ = ['ItemListView', 'item_detail']


from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView

from catalog.models import Category, Item, ItemImages, Tag


class ItemListView(ListView):
    template_name = 'catalog/item_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        categories = (
            Category.objects.filter(is_published=True)
            .prefetch_related(
                Prefetch(
                    'items',
                    queryset=Item.objects.published().prefetch_related('tags'),
                )
            )
            .only('name')
        )

        return categories


def item_detail(request, item_id):
    item = get_object_or_404(
        Item.objects.published()
        .select_related('main_image')
        .prefetch_related(
            Prefetch(
                'tags',
                queryset=Tag.objects.filter(is_published=True).only('name'),
            ),
            Prefetch('images', queryset=ItemImages.objects.only('image')),
        )
        .only(
            'name',
            'price',
            'text',
            'category__name',
            'main_image__image',
        ),
        pk=item_id,
    )
    return render(request, 'catalog/item.html', {'item': item})
