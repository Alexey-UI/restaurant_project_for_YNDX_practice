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


def item_list(request):
    return render(request, 'catalog/catalog.html', {'items': ITEMS})


def item_detail(request, item_id):
    for i in ITEMS:
        if i['id'] == item_id:
            item = i
            break
    else:
        item = None
    return render(request, 'catalog/item.html', {'item': item})
