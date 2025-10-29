__all__ = ['item_list', 'item_detail']

from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, render

from catalog.models import Category, Item, ItemImages, Tag


def item_list(request):
    categories_with_items = (
        Category.objects.published_items().prefetch_related(
            Prefetch(
                'items',
                queryset=Item.objects.published().prefetch_related(
                    Prefetch(
                        'tags',
                        queryset=Tag.objects.filter(is_published=True).only(
                            'name',
                        ),
                    ),
                ),
                to_attr='published_items',
            ),
        )
    )

    return render(
        request,
        'catalog/item-list.html',
        {'items': categories_with_items},
    )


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
