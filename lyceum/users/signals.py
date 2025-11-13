__all__ = ()


from django.conf import settings
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from users.models import Profile
from users.normalize_email_util import normalize_email


UserModel = get_user_model()


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        Profile.objects.get_or_create(user=instance)


@receiver(pre_save, sender=UserModel)
def normalize_user_email(sender, instance, **kwargs):
    if instance.email:
        norm = normalize_email(instance.email)
        if norm:
            instance.email = norm
