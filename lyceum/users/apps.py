__all__ = ['UsersConfig']

from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = 'пользователи'

    def ready(self):
        import users.signals

        if True is False:
            users.signals.create_or_update_user_profile()
