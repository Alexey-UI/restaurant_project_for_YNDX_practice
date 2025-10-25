__all__ = ['main', 'coffee']

from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render


ITEMS = [
    {
        'id': 1,
        'name': 'Хачапури по-аджарски',
        'price': 350,
        'image': 'khachapuri.jpg',
    },
    {
        'id': 2,
        'name': 'Харчо',
        'price': 450,
        'image': 'kharcho.jpg',
    },
    {
        'id': 100,
        'name': 'Хинкали',
        'price': 400,
        'image': 'khinkali.jpg',
    },
]


def main(request):
    return render(request, 'homepage/homepage.html', {'items': ITEMS})


def coffee(request):
    return HttpResponse(
        'Я чайник',
        status=HTTPStatus.IM_A_TEAPOT,
    )
