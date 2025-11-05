__all__ = ['item_list', 'item_detail']

from datetime import timedelta
from random import randint

from django.db.models import F
from django.db.models import Max, Min, Prefetch
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from catalog.models import Item, ItemImages


def new_items_view(request):
    week_ago = timezone.now() - timedelta(hours=24 * 7)
    items = Item.objects.published().filter(created_time__gte=week_ago)

    ids = items.aggregate(min_id=Min('id'), max_id=Max('id'))

    min_id, max_id = ids['min_id'], ids['max_id']
    if min_id is None:
        items = []
    else:
        random_ids = {randint(min_id, max_id) for _ in range(5)}
        items = list(items.filter(id__in=random_ids)[:5])

    context = {'items': items, 'page_title': 'Новинки'}
    return render(request, 'catalog/item_list.html', context)


def friday_items_view(request):
    queryset = Item.objects.published()
    friday_items = queryset.filter(updated_time__week_day=6)
    latest_items = friday_items.order_by('-updated_time')[:5]

    return render(
        request,
        'catalog/item_list.html',
        {'items': latest_items, 'page_title': 'Пятница'},
    )


def unverified_items_view(request):
    items = Item.objects.published().filter(
        updated_time__lt=F('created_time') + timedelta(seconds=1),
    )

    return render(
        request,
        'catalog/item_list.html',
        {'items': items, 'page_title': 'Непроверенное'},
    )


def item_list(request):
    items = Item.objects.published().order_by('category__name', 'name')

    return render(
        request,
        'catalog/item_list.html',
        {'items': items},
    )


def item_detail(request, item_id):
    image_prefetch = Prefetch(
        'images',
        queryset=ItemImages.objects.only('image'),
    )

    queryset = (
        Item.objects.published()
        .select_related('main_image')
        .prefetch_related(image_prefetch)
        .only(
            'name',
            'price',
            'text',
            'category__name',
            'main_image__image',
        )
    )

    item = get_object_or_404(queryset, pk=item_id)

    return render(request, 'catalog/item.html', {'item': item})
