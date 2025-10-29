__all__ = ['item_list', 'item_detail']

from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render

from catalog.models import Item, ItemImages


def item_list(request):
    items = Item.objects.published().order_by('category__name', 'name')

    return render(
        request,
        'catalog/item_list.html',
        {'items': items},
    )


def item_detail(request, item_id):
    item = get_object_or_404(
        Item.objects.published()
        .select_related('main_image')
        .prefetch_related(
            Prefetch(
                'images',
                queryset=ItemImages.objects.get_queryset().only('image'),
            ),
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
