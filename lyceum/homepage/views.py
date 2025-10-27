__all__ = ['main', 'coffee']

from http import HTTPStatus

from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item, Tag


def main(request):
    items = (
        Item.objects.filter(is_on_main=True, is_published=True)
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
        .order_by('name')
    )
    return render(request, 'homepage/homepage.html', {'items': items})


def coffee(request):
    return HttpResponse(
        'Я чайник',
        status=HTTPStatus.IM_A_TEAPOT,
    )
