__all__ = ['item_list', 'item_detail']

from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render

from catalog.models import Item, ItemImages, Tag


def item_list(request):
    items = (
        Item.objects.filter(is_published=True, category__is_published=True)
        .select_related('category', 'main_image')
        .prefetch_related(Prefetch('tags', queryset=Tag.objects.only('name')))
        .only(
            'id',
            'name',
            'price',
            'text',
            'category__name',
            'main_image__image',
        )
        .order_by('category__name')
    )
    return render(request, 'catalog/catalog.html', {'items': items})


def item_detail(request, item_id):
    item = get_object_or_404(
        Item.objects.filter(is_published=True, category__is_published=True)
        .select_related('category', 'main_image')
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
