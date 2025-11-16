__all__ = ()


import sys
import time

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.core.mail import send_mail
from django.core.signing import dumps
from django.db import models
from django.urls import reverse
from django.utils import timezone


BaseUser = get_user_model()


class UserManager(DjangoUserManager):

    @classmethod
    def normalize_email(cls, email):
        email = super().normalize_email(email)
        if not email:
            return email

        email = email.strip().lower()

        if '@' not in email:
            return email

        local, domain = email.split('@', 1)
        if '+' in local:
            local = local.split('+', 1)[0]

        domain = domain.lower()
        local = local.replace('.', '')
        if domain == 'ya.ru':
            domain = 'yandex.ru'
        elif domain == 'gmail.com':
            domain = 'googlemail.com'

        return f'{local}@{domain}'

    def create_user(self, username, email=None, password=None, **extra_fields):
        email = self.normalize_email(email)
        return super().create_user(username, email, password, **extra_fields)

    def create_superuser(
        self,
        username,
        email=None,
        password=None,
        **extra_fields,
    ):
        email = self.normalize_email(email)
        return super().create_superuser(
            username,
            email,
            password,
            **extra_fields,
        )

    def get_queryset(self):
        return super().get_queryset().select_related('profile')

    def active(self):
        return self.get_queryset().filter(is_active=True)

    def by_mail(self, email: str):
        return self.get_queryset().filter(email__iexact=email).first()


class Profile(models.Model):

    attempts_count = models.PositiveIntegerField(default=0)
    last_failed_attempt = models.DateTimeField(null=True, blank=True)

    def increment_attempt(self):
        self.attempts_count = (self.attempts_count or 0) + 1
        self.last_failed_attempt = timezone.now()
        self.save(update_fields=['attempts_count', 'last_failed_attempt'])

        max_attempts = getattr(settings, 'MAX_AUTH_ATTEMPTS', 5)
        if self.attempts_count >= int(max_attempts):
            user = self.user
            user.is_active = False
            user.save(update_fields=['is_active'])
            self.send_lock_email()

    def reset_attempts(self):
        if self.attempts_count != 0:
            self.attempts_count = 0
            self.save(update_fields=['attempts_count'])

    def send_lock_email(self):
        user = self.user
        token = dumps({'user_id': user.pk}, salt='unlock-account')
        uid = user.pk
        link = reverse('users:activate_unlock', args=[uid, token])
        subject = 'Восстановление доступа'
        message = (
            'Ваш аккаунт был временно заблокирован диактивирован из-за '
            'неудачных попыток входа.\n\n'
            f'Для восстановления доступа перейдите по ссылке:\n{link}\n\n'
            'Ссылка действительна 7 дней.'
        )
        send_mail(
            subject=subject,
            message=message,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', None),
            recipient_list=[user.email] if user.email else [],
            fail_silently=False,
        )

    def user_avatar_upload_to(self, filename):
        return f'avatars/user_{self.user_id}/{int(time.time())}_{filename}'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    birthday = models.DateField(blank=True, null=True)
    image = models.ImageField(
        upload_to=user_avatar_upload_to,
        blank=True,
        null=True,
    )
    coffee_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'Profile for {self.user.username}'


class User(BaseUser):
    objects = UserManager()

    class Meta:
        proxy = True
        verbose_name = 'пользователь'
        verbose_name_plural = 'пользователи'

    def __str__(self):
        return self.username or self.email


if not any(
    cmd in sys.argv
    for cmd in [
        'makemigrations',
        'migrate',
        'collectstatic',
    ]
):
    email_field = BaseUser._meta.get_field('email')
    if not email_field.unique:
        email_field._unique = True

    email_field._unique = True
