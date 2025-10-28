__all__ = ['ContextTests']

from django.db.models import QuerySet
from django.test import TestCase
from django.urls import reverse

from catalog import models


class ContextTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.published_category = models.Category.objects.create(
            is_published=True,
            name='Опубликованная категория',
            slug='published-category',
            weight=100,
        )
        cls.unpublished_category = models.Category.objects.create(
            is_published=False,
            name='Неопубликованная категория',
            slug='unpublished-category',
            weight=100,
        )

        cls.published_tag = models.Tag.objects.create(
            is_published=True,
            name='Опубликованный тег',
            slug='published-tag',
        )
        cls.unpublished_tag = models.Tag.objects.create(
            is_published=False,
            name='Неопубликованный тег',
            slug='unpublished-tag',
        )

        cls.unpublished_item = models.Item.objects.create(
            name='Неопубликованный товар',
            category=cls.published_category,
            text='превосходно',
            is_published=False,
            price=100,
        )
        cls.published_item1 = models.Item.objects.create(
            name='Опубликованный товар',
            category=cls.published_category,
            text='роскошно',
            is_published=True,
            is_on_main=True,
            price=200,
        )

        cls.published_item2 = models.Item.objects.create(
            name='Второй опубликованный товар',
            category=cls.published_category,
            text='превосходно и роскошно',
            is_published=True,
            is_on_main=True,
            price=300,
        )

        cls.published_item1.tags.add(cls.published_tag.pk)
        cls.unpublished_item.tags.add(cls.unpublished_tag.pk)

    # отображаюся только те, у которых is_on_main=True
    def test_homepage_context(self):
        response = self.client.get(reverse('homepage:main'))
        self.assertIn('items', response.context)
        items = response.context['items']
        self.assertIsInstance(items, QuerySet)
        self.assertEqual(len(items), 2)
        self.assertIn(self.published_item1, items)
        self.assertIn(self.published_item2, items)
        self.assertNotIn(self.unpublished_item, items)

    # только опубликованные
    def test_item_list_context(self):
        response = self.client.get(reverse('catalog:item-list'))
        self.assertIn('categories', response.context)
        categories = response.context['categories']
        self.assertIsInstance(categories, QuerySet)
        self.assertEqual(categories.model, models.Category)
        self.assertEqual(categories.count(), 1)
        category = categories.first()
        self.assertTrue(hasattr(category, 'published_items'))
        published_items = category.published_items
        self.assertEqual(len(published_items), 2)

    # получаем правильные детали о товаре
    def test_item_detail_context(self):
        response = self.client.get(
            reverse(
                'catalog:item-detail',
                args=[self.published_item1.pk],
            ),
        )
        item = response.context['item']
        self.assertEqual(item, self.published_item1)

    # ошибка, если к ноунейм товару обращаемся
    def test_item_detail_unpublished_404(self):
        url = reverse('catalog:item-detail', args=[self.unpublished_item.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
