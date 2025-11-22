__all__ = ()

from django.contrib.auth.backends import ModelBackend

from users.models import User


class EmailBackend(ModelBackend):

    def authenticate(self, request, username=None, password=None, **kwargs):
        login = username or kwargs.get('email') or kwargs.get('username')

        if not login or not password:
            return None

        is_email = '@' in login

        if is_email:
            normalized = User.objects.normalize_email(login)
            user = self._get_user_by_email(normalized, password)
            if user:
                return user

        return self._get_user_by_username(login, password)

    def _get_user_by_username(self, username, password):
        try:
            user = User.objects.get(username=username)
            return self._check_credentials(user, password)
        except User.DoesNotExist:
            return None

    def _get_user_by_email(self, email, password):
        user = User.objects.by_mail(email)
        if user:
            return self._check_credentials(user, password)

        return None

    def _check_credentials(self, user, password):
        if not self.user_can_authenticate(user):
            return None

        profile = getattr(user, 'profile', None)

        if user.check_password(password):
            if profile:
                profile.register_success()
                return user

        if profile:
            profile.register_failure()

        return None
