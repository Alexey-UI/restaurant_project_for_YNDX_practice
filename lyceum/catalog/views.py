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
    min_id, max_id = items.aggregate(Min('id'), Max('id')).values()
    if min_id is None:
        items = []
    else:
        random_ids = set()
        while len(random_ids) < 3:
            random_ids.add(randint(min_id, max_id))

        items = list(items.filter(id__in=random_ids)[:5])

    context = {'items': items, 'page_title': 'Новинки'}
    return render(request, 'catalog/item_list.html', context)


def friday_items_view(request):
    items = (
        Item.objects.published()
        .filter(updated_time__week_day=6)
        .order_by('-updated_time')[:5]
    )
    context = {'items': items, 'page_title': 'Пятница'}
    return render(request, 'catalog/item_list.html', context)


def unverified_items_view(request):
    items = Item.objects.published().filter(
        updated_time__lt=F('created_time') + timedelta(seconds=1),
    )
    context = {'items': items, 'page_title': 'Непроверенное'}
    return render(request, 'catalog/item_list.html', context)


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
