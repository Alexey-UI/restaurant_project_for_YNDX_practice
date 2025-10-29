from django.urls import path

from catalog import views


app_name = 'catalog'

urlpatterns = [
    path('', views.ItemListView.as_view(), name='item-list'),
    path('<int:item_id>/', views.item_detail, name='item-detail'),
]
