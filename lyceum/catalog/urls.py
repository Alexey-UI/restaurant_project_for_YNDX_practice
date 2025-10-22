from django.urls import path

from catalog import views


app_name = "catalog"

urlpatterns = [
    path("", views.item_list, name="item-list"),
    path("<int:item_id>/", views.item_detail, name="item-detail"),
]
