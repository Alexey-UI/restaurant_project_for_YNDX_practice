__all__ = ['main', 'coffee', 'echo', 'echo_submit']

from http import HTTPStatus

from django.db.models import Prefetch
from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render
from django.views.decorators.http import require_POST

from catalog.models import Item, Tag
from homepage.forms import EchoForm


def echo(request):
    if request.method == 'GET':
        form = EchoForm()
        return render(request, 'homepage/echo.html', {'form': form})

    return HttpResponseNotAllowed(['GET'])


@require_POST
def echo_submit(request):
    if request.method == 'POST':
        form = EchoForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            response = HttpResponse(
                text,
                content_type='text/plain; charset=utf-8',
            )
            return response

        return HttpResponse(
            'Ошибка: неверные данные, нехорошо получилось',
            content_type='text/plain',
        )

    return HttpResponseNotAllowed(['POST'])


def main(request):
    tags_prefetch = Prefetch('tags', queryset=Tag.objects.only('name'))

    queryset = (
        Item.objects.filter(is_on_main=True, is_published=True)
        .select_related('category', 'main_image')
        .prefetch_related(tags_prefetch)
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

    return render(request, 'homepage/homepage.html', {'items': queryset})


def coffee(request):
    return HttpResponse(
        'Я чайник',
        status=HTTPStatus.IM_A_TEAPOT,
    )
