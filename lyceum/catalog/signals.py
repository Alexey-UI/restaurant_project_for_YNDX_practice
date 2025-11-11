__all__ = ()


import os
from pathlib import Path

from django.conf import settings
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django_cleanup.signals import cleanup_pre_delete
from sorl.thumbnail import delete as delete_thumbnails

from catalog.models import Category, Tag
from catalog.normalize_util import normalize_name


@receiver(pre_save, sender=Category)
@receiver(pre_save, sender=Tag)
def fill_normalized_name(sender, instance, **kwargs):
    instance.normalized_name = normalize_name(instance.name)


@receiver(cleanup_pre_delete)
def cleanup_thumbnails_and_empty_dirs(sender, file, **kwargs):
    _delete_sorl_thumbnails(file)
    _cleanup_empty_cache_dirs()


def _delete_sorl_thumbnails(file):
    try:
        delete_thumbnails(file)
    except Exception:
        return


def _cleanup_empty_cache_dirs():
    try:
        media_root = Path(settings.MEDIA_ROOT).resolve()
        cache_root = media_root / 'cache'
    except Exception:
        return

    if not cache_root.is_dir():
        return

    for dirpath, dirnames, filenames in os.walk(cache_root, topdown=False):
        if _is_empty_dir(dirnames, filenames):
            _try_remove_dir(dirpath)


def _is_empty_dir(dirnames, filenames):
    return not dirnames and not filenames


def _try_remove_dir(dirpath):
    path = Path(dirpath)
    try:
        path.rmdir()
    except OSError:
        return
