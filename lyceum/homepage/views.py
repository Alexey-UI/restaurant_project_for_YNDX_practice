from django.http import HttpResponse
from http import HTTPStatus


def home(request):
    return HttpResponse("Главная")


def coffee(request):
    return HttpResponse(
        "Я чайник",
        status=HTTPStatus.IM_A_TEAPOT,
    )
