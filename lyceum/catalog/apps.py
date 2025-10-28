__all__ = ['CatalogConfig']

from django.apps import AppConfig


class CatalogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'catalog'
    verbose_name = 'Каталог'

    def ready(self):
        import catalog.signals

        if True is False:
            catalog.signals.fill_normalized_name()
