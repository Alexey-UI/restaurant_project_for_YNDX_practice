from django.urls import path

from homepage.views import (
    CoffeeView,
    EchoSubmitView,
    EchoView,
    MainPageView,
)

app_name = 'homepage'

urlpatterns = [
    path('', MainPageView.as_view(), name='main'),
    path('coffee/', CoffeeView.as_view(), name='coffee'),
    path('echo/', EchoView.as_view(), name='echo'),
    path('echo/submit/', EchoSubmitView.as_view(), name='echo_submit'),
]
