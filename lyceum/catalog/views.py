__all__ = ['item_list', 'item_detail']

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


def item_list(request):
    return render(request, 'catalog.html', {'items': ITEMS})


def item_detail(request, item_id):
    item = next((i for i in ITEMS if i['id'] == item_id), None)
    return render(request, 'item.html', {'item': item})
