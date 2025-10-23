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
        'id': 1,
        'name': 'Хачапури по-аджарски',
        'price': 350,
        'image': 'khachapuri.jpg',
    },
    {
        'id': 1,
        'name': 'Хачапури по-аджарски',
        'price': 350,
        'image': 'khachapuri.jpg',
    },
]


def main(request):
    return render(request, 'homepage/homepage.html', {'items': ITEMS})


def coffee(request):
    return HttpResponse(
        'Я чайник',
        status=HTTPStatus.IM_A_TEAPOT,
    )
