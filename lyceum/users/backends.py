__all__ = ()

from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

from users.normalize_email_util import normalize_email

User = get_user_model()


class EmailBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        username = username or kwargs.get('email') or kwargs.get('username')
        if not username or not password:
            return None

        user = self._get_user_by_username(username, password)
        if user:
            return user

        normalized_email = normalize_email(username)
        if normalized_email:
            return self._get_user_by_email(normalized_email, password)

        return None

    def _get_user_by_username(self, username, password):
        try:
            user = User.objects.get(username=username)
            return self._check_credentials(user, password)
        except User.DoesNotExist:
            return None

    def _get_user_by_email(self, email, password):
        try:
            user = User.objects.get(email__iexact=email)
            return self._check_credentials(user, password)
        except User.DoesNotExist:
            return None

    def _check_credentials(self, user, password):
        if not self.user_can_authenticate(user):
            return None

        if user.check_password(password):
            self._reset_attempts(user)
            return user
        else:
            self._increment_attempt(user)
            return None

    def _reset_attempts(self, user):
        if hasattr(user, 'profile'):
            user.profile.reset_attempts()

    def _increment_attempt(self, user):
        if hasattr(user, 'profile'):
            user.profile.increment_attempt()
