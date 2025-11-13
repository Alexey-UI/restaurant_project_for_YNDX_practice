__all__ = ()


from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from users.models import Profile

UserModel = get_user_model()


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        Profile.objects.get_or_create(user=instance)


@receiver(pre_save, sender=UserModel)
def ensure_unique_email(sender, instance, **kwargs):
    if instance.email:
        existing = UserModel.objects.filter(email__iexact=instance.email)
        if instance.pk:
            existing = existing.exclude(pk=instance.pk)

        if existing.exists():
            raise ValidationError('Пользователь с таким email уже существует.')
