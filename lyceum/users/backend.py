__all__ = ()

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.utils import timezone

User = get_user_model()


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

        user = self._get_user_by_username(login, password)
        return user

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

        profile = getattr(user, 'profile', None)

        if user.check_password(password):
            profile.attempts_count = 0
            profile.save(update_fields=['attempts_count'])

            return user

        if profile:
            profile.attempts_count += (profile.attempts_count or 0) + 1
            profile.last_failed_attempt = timezone.now()
            profile.save(
                update_fields=['attempts_count', 'last_failed_attempt'],
            )

            max_attempts = int(getattr(settings, 'MAX_AUTH_ATTEMPTS', 5))

            if profile.attempts_count >= max_attempts:
                user.is_active = False
                user.save(update_fields=['is_active'])
                profile.send_lock_email()

        return None
