from django.urls import path

from . import views

urlpatterns = [
    path("", views.item_list, name="item_list"),
    path("<int:item_number>/", views.item_detail, name="item_detail"),
]
