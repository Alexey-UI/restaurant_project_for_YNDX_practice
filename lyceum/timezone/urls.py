from django.urls import path

from timezone.views import set_timezone

urlpatterns = [
    path('set_timezone/', set_timezone, name='set_timezone'),
]
