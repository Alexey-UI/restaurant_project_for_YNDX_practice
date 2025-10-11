from django.urls import path, re_path, register_converter

from . import views


class ConverterForInt:
    regex = r"0*[1-9]\d*"

    def to_python(self, value):
        return int(value)

    def to_url(self, value):
        return str(value)


register_converter(ConverterForInt, "int_converter")

urlpatterns = [
    path("", views.item_list, name="item-list"),
    path("<int:item_id>/", views.item_detail, name="item-detail"),
    re_path(
        r"re/(?P<item_number>0*[1-9][0-9]*)/$",
        views.item_number,
        name="re-expr",
    ),
    path(
        "converter/<int_converter:item_number>/",
        views.item_number,
        name="int-converter",
    ),
]
