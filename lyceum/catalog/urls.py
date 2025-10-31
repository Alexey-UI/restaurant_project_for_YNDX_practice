from django.urls import path

from catalog import views


app_name = 'catalog'

urlpatterns = [
    path('', views.item_list, name='item-list'),
    path('<int:item_id>/', views.item_detail, name='item-detail'),
    path('new/', views.new_items_view, name='new-items'),
    path('friday/', views.friday_items_view, name='friday-items'),
    path('unverified/', views.unverified_items_view, name='unverified-items'),
]
