__all__ = ['ModelManagersTests']

from django.test import TestCase

from catalog.models import Category, Item, Tag


class ModelManagersTests(TestCase):
    def setUp(self):
        self.category1 = Category.objects.create(
            is_published=True,
            name='Категория 1',
            slug='published category1',
        )
        self.category2 = Category.objects.create(
            is_published=True,
            name='Категория 2',
            slug='published category2',
        )
        self.category_unpublished = Category.objects.create(
            is_published=False,
            name='Неопубликованная категория',
            slug='unpublished category',
        )

        self.tag1 = Tag.objects.create(
            name='Тег 1',
            slug='tag1',
            is_published=True,
        )

        self.item1 = Item.objects.create(
            name='Товар 1',
            text='Превосходно',
            category=self.category1,
            price=100,
            is_published=True,
        )
        self.item1.tags.add(self.tag1)

        self.item2 = Item.objects.create(
            name='Товар 2',
            text='Роскошно',
            category=self.category1,
            price=200,
            is_published=True,
        )

        self.item_unpublished = Item.objects.create(
            name='Неопубликованный товар',
            text='Роскошно',
            category=self.category1,
            price=300,
            is_published=False,
        )

        self.item_in_unpublished_category = Item.objects.create(
            name='Товар в неопубликованной категории',
            text='Превосходно',
            category=self.category_unpublished,
            price=400,
            is_published=True,
        )

    def test_category_manager_with_published_items(self):
        categories = Category.objects.published_items()

        self.assertEqual(categories.count(), 1)
        self.assertEqual(categories[0].name, 'Категория 1')

    def test_item_manager_published_selects_needed_fields(self):
        items = Item.objects.published()
        published_items_count = items.count()
        self.assertEqual(published_items_count, 2)
        item_names = [item.name for item in items]
        self.assertIn(self.item1.name, item_names)
        self.assertIn(self.item2.name, item_names)
        self.assertNotIn(self.item_unpublished.name, item_names)
        self.assertNotIn(self.item_in_unpublished_category.name, item_names)

    def test_published_items_exclude_unpublished(self):
        items = Item.objects.published()

        self.assertEqual(items.count(), 2)
        self.assertNotIn(self.item_unpublished, items)
        self.assertNotIn(self.item_in_unpublished_category, items)

    def test_category_without_published_items_not_shown(self):
        categories = Category.objects.published_items()

        category_names = [cat.name for cat in categories]
        self.assertIn('Категория 1', category_names)
        self.assertNotIn('Категория 2', category_names)
        self.assertNotIn('Неопубликованная категория', category_names)
