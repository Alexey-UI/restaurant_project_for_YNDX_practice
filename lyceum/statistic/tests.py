from datetime import timedelta
from http import HTTPStatus
import shutil
import tempfile

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import override_settings, TestCase
from django.urls import reverse
from django.utils import timezone


from catalog.models import Category, Item
from rating.models import Rating


User = get_user_model()


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class UserStatisticsViewTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_user_statistics_correct_values(self):
        user = User.objects.create_user(username='user1', password='123')
        self.client.force_login(user)

        category = Category.objects.create(name='Cat')

        item1 = Item.objects.create(name='A', category=category)
        item2 = Item.objects.create(name='B', category=category)
        item3 = Item.objects.create(name='C', category=category)

        Rating.objects.create(
            user=user,
            item=item1,
            value=5,
            updated=timezone.now() - timedelta(days=1),
        )
        Rating.objects.create(
            user=user,
            item=item2,
            value=4,
            updated=timezone.now(),
        )
        Rating.objects.create(user=user, item=item3, value=1)

        response = self.client.get(reverse('statistic:user-statistics'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        stats = response.context.get('user_stats')
        self.assertIsNotNone(stats)

        self.assertEqual(stats['total_ratings'], 3)
        self.assertEqual(stats['average_rating'], round((5 + 4 + 1) / 3, 2))

        self.assertEqual(stats['best_item'], item1)
        self.assertEqual(stats['worst_item'], item3)


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class UserRatedItemsViewTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_sorted_by_value_and_updated(self):
        user = User.objects.create_user(username='user1', password='123')
        self.client.force_login(user)

        category = Category.objects.create(name='Cat')

        item1 = Item.objects.create(name='A', category=category)
        item2 = Item.objects.create(name='B', category=category)
        item3 = Item.objects.create(name='C', category=category)

        r1 = Rating.objects.create(
            user=user,
            item=item1,
            value=5,
        )

        r2 = Rating.objects.create(
            user=user,
            item=item2,
            value=5,
        )

        r3 = Rating.objects.create(
            user=user,
            item=item3,
            value=4,
            updated=timezone.now(),
        )

        ts1 = timezone.now() - timedelta(seconds=5)
        ts2 = timezone.now()
        ts3 = timezone.now()

        Rating.objects.filter(pk=r1.pk).update(updated=ts1)
        Rating.objects.filter(pk=r2.pk).update(updated=ts2)
        Rating.objects.filter(pk=r3.pk).update(updated=ts3)

        r1.refresh_from_db()
        r2.refresh_from_db()
        r3.refresh_from_db()
        response = self.client.get(reverse('statistic:user-rated-items'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        items = list(response.context['rated_items'])
        self.assertEqual(items, [r2, r1, r3])


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class ItemStatisticsViewTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_item_statistics_correct(self):
        user1 = User.objects.create_user(username='user1')
        user2 = User.objects.create_user(username='user2')
        user3 = User.objects.create_user(username='user3')
        self.client.force_login(user1)

        category = Category.objects.create(name='Cat')

        item = Item.objects.create(name='A', category=category)

        r1 = Rating.objects.create(
            user=user1,
            item=item,
            value=4,
        )
        r2 = Rating.objects.create(
            user=user2,
            item=item,
            value=5,
        )
        r3 = Rating.objects.create(
            user=user3,
            item=item,
            value=3,
        )

        ts1 = timezone.now() - timedelta(seconds=5)
        ts2 = timezone.now()
        ts3 = timezone.now()

        Rating.objects.filter(pk=r1.pk).update(updated=ts1)
        Rating.objects.filter(pk=r2.pk).update(updated=ts2)
        Rating.objects.filter(pk=r3.pk).update(updated=ts3)

        r1.refresh_from_db()
        r2.refresh_from_db()
        r3.refresh_from_db()
        response = self.client.get(reverse('statistic:item-statistics'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        items_stats = response.context.get('items_stats')
        self.assertTrue(items_stats, 'items_stats must not be empty')

        stats = items_stats[0]

        self.assertEqual(stats['avg_rating'], round((4 + 5 + 3) / 3, 2))
        self.assertEqual(stats['rating_count'], 3)
        self.assertEqual(stats['max_rating'], 5)
        self.assertEqual(stats['min_rating'], 3)

        self.assertEqual(stats['last_max_user'], user2)

        self.assertEqual(stats['last_min_user'], user3)


class UserStatisticsEmptyTests(TestCase):
    def test_user_statistics_empty(self):
        user = User.objects.create_user(username='u1', password='123')
        self.client.force_login(user)

        response = self.client.get(reverse('statistic:user-statistics'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        stats = response.context.get('user_stats')
        self.assertIsNone(stats, 'user_stats должен быть пустым тут')

        self.assertContains(response, 'У вас пока нет оценок.')


class UserRatedItemsEmptyTests(TestCase):
    def test_no_rated_items(self):
        user = User.objects.create_user(username='u1', password='123')
        self.client.force_login(user)

        response = self.client.get(reverse('statistic:user-rated-items'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        items = list(response.context['rated_items'])
        self.assertEqual(items, [], 'rated_items тоже должен быть пустым тут')

        self.assertContains(response, 'Вы еще не оценили ни одного товара.')


class ItemStatisticsEmptyTests(TestCase):
    def test_no_item_statistics(self):
        user = User.objects.create_user(username='u1', password='123')
        self.client.force_login(user)

        response = self.client.get(reverse('statistic:item-statistics'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

        stats = response.context.get('items_stats')
        self.assertEqual(
            stats,
            [],
            'items_stats должен быть пустым списком при отсутствии оценок',
        )

        self.assertContains(response, 'Пока нет товаров с оценками.')
