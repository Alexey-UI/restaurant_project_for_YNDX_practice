__all__ = ()

from http import HTTPStatus

from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render
from django.views import View

from catalog.models import Item
from homepage.forms import EchoForm


class EchoView(View):
    def get(self, request):
        form = EchoForm()
        return render(request, 'homepage/echo.html', {'form': form})

    def http_method_not_allowed(self, request, *args, **kwargs):
        return HttpResponseNotAllowed(['GET'])


class EchoSubmitView(View):
    def post(self, request):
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

    def http_method_not_allowed(self, request, *args, **kwargs):
        return HttpResponseNotAllowed(['POST'])


class MainPageView(View):
    template_name = 'homepage/homepage.html'

    def get(self, request):
        items = Item.objects.on_main().order_by('name')
        return render(request, self.template_name, {'items': items})


class CoffeeView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)

        profile = request.user.profile
        profile.coffee_count += 1
        profile.save(update_fields=['coffee_count'])

        return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)

    def post(self, request):
        if not request.user.is_authenticated:
            return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)

        profile = request.user.profile
        profile.coffee_count += 1
        profile.save(update_fields=['coffee_count'])

        return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)
