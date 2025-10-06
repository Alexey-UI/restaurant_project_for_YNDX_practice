from django.urls import path, re_path

from . import views

urlpatterns = [
    path("", views.item_list, name="item_list"),
    path("<int:item_id>/", views.item_detail, name="item_detail"),
    re_path(
        "re/(?P<item_number>[1-9][0-9]*)/$",
        views.item_number,
        name="item_number",
    ),
]
