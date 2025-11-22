from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


app_name = 'lyceum'

urlpatterns = [
    path('about/', include('about.urls')),
    path('admin/', admin.site.urls),
    path('auth/', include('users.urls')),
    path('auth/', include('django.contrib.auth.urls')),
    path('catalog/', include('catalog.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('download/', include('download.urls')),
    path('i18n/', include('django.conf.urls.i18n')),
    path('feedback/', include('feedback.urls')),
    path('rating/', include('rating.urls')),
    path('statistics/', include('statistic.urls')),
    path('timezone/', include('timezone.urls')),
    path('', include('homepage.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )

if settings.DEBUG and not settings.IS_TESTING:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()
