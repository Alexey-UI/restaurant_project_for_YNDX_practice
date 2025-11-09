__all__ = ['main', 'coffee', 'echo', 'echo_submit']

from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import redirect, render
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

            return HttpResponse(
                text,
                content_type='text/plain; charset=utf-8',
            )

        return HttpResponse(
            'Ошибка: неверные данные, нехорошо получилось',
            content_type='text/plain',
        )

    return HttpResponseNotAllowed(['POST'])


def main(request):
    base_qs = Item.objects.filter(is_on_main=True, is_published=True)
    optimized_qs = base_qs.select_related('category', 'main_image')
    tags_qs = Prefetch('tags', queryset=Tag.objects.only('name'))

    items = (
        optimized_qs.prefetch_related(tags_qs)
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


@login_required
def coffee(request):
    if request.method == 'POST':
        profile = request.user.profile
        profile.coffee_count = profile.coffee_count + 1
        profile.save(update_fields=['coffee_count'])
        return redirect('users:profile')

    return HttpResponse(
        'Я чайник',
        status=HTTPStatus.IM_A_TEAPOT,
    )
