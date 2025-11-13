__all__ = ()


import sys
import time

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.db import models


BaseUser = get_user_model()


class UserManager(DjangoUserManager):

    def get_queryset(self):
        return super().get_queryset().select_related('profile')

    def active(self):
        return self.get_queryset().filter(is_active=True)

    def by_mail(self, email: str):
        return self.get_queryset().filter(email__iexact=email).first()


class Profile(models.Model):

    def user_avatar_upload_to(self, filename):
        return f'avatars/user_{self.user_id}/{time.time()}_{filename}'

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
