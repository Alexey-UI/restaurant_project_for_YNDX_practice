from django.http import HttpResponse


def item_list(request):
    return HttpResponse("Список элементов")


def item_detail(request, item_id):
    return HttpResponse("Подробно элемент")


def item_number(request, item_number):
    return HttpResponse(item_number)
