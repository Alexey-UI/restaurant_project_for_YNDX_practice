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

    def test_item_manager_published_selects_needed_fields(self):
        items = Item.objects.published()
        published_items_count = items.count()
        self.assertEqual(published_items_count, 2)
        item_names = [item.name for item in items]
        self.assertIn(self.item1.name, item_names)
        self.assertIn(self.item2.name, item_names)
        self.assertNotIn(self.item_unpublished.name, item_names)
        self.assertNotIn(self.item_in_unpublished_category.name, item_names)

    def test_item_manager_published_only_selected_fields(self):
        items = Item.objects.published()
        item = items.first()
        self.assertEqual(item.name, 'Товар 1')
        self.assertEqual(item.text, 'Превосходно')
        self.assertEqual(item.price, 100)
        self.assertEqual(item.category.name, 'Категория 1')
        # проверяем не борщит ли изначально с запросами
        with self.assertNumQueries(1):
            _ = item.is_published

        with self.assertNumQueries(1):
            _ = item.is_on_main

    def test_item_manager_on_main_necessary_fields(self):
        self.item1.is_on_main = True
        self.item1.save()

        items = Item.objects.on_main()
        item = items.first()

        self.assertTrue(hasattr(item, '_prefetched_objects_cache'))
        self.assertIn('tags', item._prefetched_objects_cache)
        self.assertEqual(item.name, 'Товар 1')
        self.assertEqual(item.text, 'Превосходно')
        self.assertEqual(item.category.name, 'Категория 1')

    def test_item_manager_on_main_unnecessary_fields(self):
        self.item1.is_on_main = True
        self.item1.save()

        items = Item.objects.on_main()
        item = items.first()

        with self.assertNumQueries(0):
            prefetched_tags = item._prefetched_objects_cache['tags']
            self.assertEqual(len(prefetched_tags), 1)

            self.assertEqual(prefetched_tags[0].name, 'Тег 1')

    def test_is_published_field_not_loaded_in_queries(self):
        items = Item.objects.published()

        item = items.first()

        with self.assertNumQueries(1):
            _ = item.is_published

    def test_on_main_prefetched_objects_cache(self):
        self.item1.is_on_main = True
        self.item1.save()

        items = Item.objects.on_main()
        item = items.first()

        self.assertTrue(hasattr(item, '_prefetched_objects_cache'))
        self.assertIn('tags', item._prefetched_objects_cache)

        with self.assertNumQueries(0):
            tags = list(item.tags.all())
            self.assertEqual(len(tags), 1)
            self.assertEqual(tags[0].name, 'Тег 1')

    def test_published_has_tags_prefetch_cache(self):
        items = Item.objects.published()
        item = items.first()

        self.assertTrue(hasattr(item, '_prefetched_objects_cache'))
        self.assertIn('tags', item._prefetched_objects_cache)

        with self.assertNumQueries(0):
            tags = list(item.tags.all())
            self.assertEqual(len(tags), 1)
            self.assertEqual(tags[0].name, 'Тег 1')
