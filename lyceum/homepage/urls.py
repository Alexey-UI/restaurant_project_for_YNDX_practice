from django.urls import path

from homepage import views


app_name = "homepage"

urlpatterns = [
    path("", views.main, name="main"),
    path("coffee/", views.coffee, name="coffee"),
]
