from http import HTTPStatus

from django.http import HttpResponse


def home(request):
    return HttpResponse("Главная")


def coffee(request):
    return HttpResponse(
        "Я чайникqwerty чайник чайник3 (чайник) чайник!",
        status=HTTPStatus.IM_A_TEAPOT,
    )
