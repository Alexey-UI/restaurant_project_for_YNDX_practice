__all__ = ['fill_normalized_name']

from django.db.models.signals import pre_save
from django.dispatch import receiver

from catalog.models import Category, Tag
from catalog.normalize_util import normalize_name


@receiver(pre_save, sender=Category)
@receiver(pre_save, sender=Tag)
def fill_normalized_name(sender, instance, **kwargs):
    instance.normalized_name = normalize_name(instance.name)
