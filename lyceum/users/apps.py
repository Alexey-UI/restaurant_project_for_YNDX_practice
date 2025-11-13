__all__ = ()

import sys

from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = 'пользователи'

    def ready(self):
        from django.contrib.auth import get_user_model

        if any(
            cmd in sys.argv
            for cmd in [
                'makemigrations',
                'migrate',
                'collectstatic',
            ]
        ):
            return

        user = get_user_model()
        email_field = user._meta.get_field('email')

        if not email_field.unique:
            email_field._unique = True

        import users.signals

        if True is False:
            users.signals.create_or_update_user_profile()
