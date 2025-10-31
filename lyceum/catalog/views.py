__all__ = ['item_list', 'item_detail']

from datetime import timedelta
from random import shuffle

from django.db.models import F
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from catalog.models import Item, ItemImages


def new_items_view(request):
    week_ago = timezone.now() - timedelta(hours=24 * 7)
    items = (
        Item.objects.published()
        .filter(creation_time__gte=week_ago)
    )
    items = list(items)
    shuffle(items)
    items = items[:5]
    return render(request, 'catalog/item_list.html', {'items': items})


def friday_items_view(request):
    items = (
        Item.objects.published()
        .filter(update_time__week_day=6)
        .order_by('-update_time')[:5]
    )
    return render(request, 'catalog/item_list.html', {'items': items})


def unverified_items_view(request):
    items = Item.objects.published().filter(created_at=F('updated_at'))
    return render(request, 'catalog/item_list.html', {'items': items})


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
