__all__ = ()
from django.urls import path
from .views import UserStatisticsView, UserRatedItemsView, ItemStatisticsView

app_name = 'statistic'

urlpatterns = [
    path('user/', UserStatisticsView.as_view(), name='user-statistics'),
    path('user/items/', UserRatedItemsView.as_view(), name='user-rated-items'),
    path('items/', ItemStatisticsView.as_view(), name='item-statistics'),
]
