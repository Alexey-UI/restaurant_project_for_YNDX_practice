__all__ = ()

from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render

from catalog.models import Item, ItemImages


def new_items_view(request):
    context = {
        'items': Item.objects.new_items(),
        'page_title': 'Новинки',
    }
    return render(request, 'catalog/item_list.html', context)


def friday_items_view(request):
    context = {
        'items': Item.objects.friday_items(),
        'page_title': 'Пятница',
    }
    return render(request, 'catalog/item_list.html', context)


def unverified_items_view(request):
    context = {
        'items': Item.objects.unverified(),
        'page_title': 'Непроверенное',
    }
    return render(request, 'catalog/item_list.html', context)


def item_list(request):
    context = {
        'items': Item.objects.published().order_by('category__name', 'name'),
    }
    return render(request, 'catalog/item_list.html', context)


def item_detail(request, item_id):
    images_qs = ItemImages.objects.only('image')
    images_prefetch = Prefetch('images', queryset=images_qs)

    qs = Item.objects.published()
    qs = qs.select_related('main_image')
    qs = qs.prefetch_related(images_prefetch)
    qs = qs.only(
        'name',
        'price',
        'text',
        'category__name',
        'main_image__image',
    )

    item = get_object_or_404(qs, pk=item_id)
    return render(request, 'catalog/item.html', {'item': item})
