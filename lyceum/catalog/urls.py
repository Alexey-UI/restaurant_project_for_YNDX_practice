from django.urls import path, re_path, register_converter

from lyceum.catalog.convertes import ConverterForInt
from . import views


register_converter(ConverterForInt, "int_converter")

urlpatterns = [
    path("", views.item_list, name="item-list"),
    path("<int:item_id>/", views.item_detail, name="item-detail"),
    re_path(
        r"^re/(?P<item_number>0*[1-9]\d*)/$",
        views.item_number,
        name="re-expr",
    ),
    path(
        "converter/<int_converter:item_number>/",
        views.item_number,
        name="int-converter",
    ),
]
