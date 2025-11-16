from django.urls import path

from catalog.views import (
    FridayItemsView,
    ItemDetailView,
    ItemListView,
    NewItemsView,
    UnverifiedItemsView,
)


app_name = 'catalog'

urlpatterns = [
    path('', ItemListView.as_view(), name='item-list'),
    path('<int:item_id>/', ItemDetailView.as_view(), name='item-detail'),
    path('new/', NewItemsView.as_view(), name='new-items'),
    path('friday/', FridayItemsView.as_view(), name='friday-items'),
    path(
        'unverified/',
        UnverifiedItemsView.as_view(),
        name='unverified-items',
    ),
]
