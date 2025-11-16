__all__ = ()

from datetime import timedelta
from random import randint

from django.db import models
from django.db.models import F, Max, Min, Prefetch
from django.utils import timezone


class ItemQuerySet(models.QuerySet):
    def published(self):
        from catalog.models import Tag

        return (
            self.filter(is_published=True, category__is_published=True)
            .select_related('category')
            .prefetch_related(
                Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only('name', 'text', 'price', 'category__name')
        )

    def on_main(self):
        return (
            self.published()
            .filter(is_on_main=True)
            .select_related('main_image')
            .only(
                'id',
                'name',
                'text',
                'price',
                'category__name',
                'main_image__image',
            )
        )

    def new_items(self):
        week_ago = timezone.now() - timedelta(days=7)
        items = self.published().filter(created_time__gte=week_ago)

        ids = items.aggregate(min_id=Min('id'), max_id=Max('id'))
        min_id, max_id = ids['min_id'], ids['max_id']

        if min_id is None:
            return self.none()

        random_ids = {randint(min_id, max_id) for _ in range(5)}
        return items.filter(id__in=random_ids)[:5]

    def friday_items(self):
        return (
            self.published()
            .filter(updated_time__week_day=6)
            .order_by('-updated_time')[:5]
        )

    def unverified(self):
        return self.published().filter(
            updated_time__lt=F('created_time') + timedelta(seconds=1),
        )

    def for_detail(self):
        from catalog.models import ItemImages

        images_qs = ItemImages.objects.only('image')
        images_prefetch = Prefetch('images', queryset=images_qs)

        return (
            self.published()
            .select_related('main_image')
            .prefetch_related(images_prefetch)
            .only(
                'name',
                'price',
                'text',
                'category__name',
                'main_image__image',
            )
        )


class ItemManager(models.Manager):
    def get_queryset(self):
        return ItemQuerySet(self.model, using=self._db)

    # перейдаем задание в ItemQuerySet
    def __getattr__(self, name):
        if name in dir(ItemQuerySet):
            return getattr(self.get_queryset(), name)

        raise AttributeError(
            f'{self.__class__.__name__} has no attribute {name}',
        )
