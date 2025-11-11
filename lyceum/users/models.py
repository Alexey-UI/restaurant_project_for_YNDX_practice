__all__ = ()


import time

from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import models

from users.managers import UserManager

BaseUser = get_user_model()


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
