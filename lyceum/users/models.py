__all__ = ['Profile']


import time

from django.conf import settings
from django.db import models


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
