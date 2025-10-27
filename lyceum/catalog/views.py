__all__ = ['item_list', 'item_detail']

from django.db.models import Prefetch
from django.http import Http404
from django.shortcuts import render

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
    item = (
        Item.objects.filter(pk=item_id, is_published=True)
        .select_related('category', 'main_image')
        .prefetch_related(
            Prefetch('tags', queryset=Tag.objects.only('name')),
            Prefetch('images', queryset=ItemImages.objects.only('image')),
        )
        .only(
            'name',
            'price',
            'text',
            'category__name',
            'main_image__image',
        )
        .first()
    )
    if not item:
        raise Http404('Товар не найден или не опубликован.')
    return render(request, 'catalog/item.html', {'item': item})
