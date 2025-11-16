from django.urls import path

from download.views import DownloadImageView

app_name = 'download'

urlpatterns = [
    path('<path:path>', DownloadImageView.as_view(), name='download_image'),
]
