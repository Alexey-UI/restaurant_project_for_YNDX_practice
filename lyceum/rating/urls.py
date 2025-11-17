from django.urls import path

from rating.views import DeleteRatingView, SetRatingView

app_name = 'rating'

urlpatterns = [
    path('set/<int:item_id>/', SetRatingView.as_view(), name='set-rating'),
    path(
        'delete/<int:item_id>/',
        DeleteRatingView.as_view(),
        name='delete-rating',
    ),
]
