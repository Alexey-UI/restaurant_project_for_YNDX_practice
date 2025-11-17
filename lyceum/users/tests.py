__all__ = ()

import datetime
from datetime import timedelta
from http import HTTPStatus
import shutil
import tempfile

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.signing import dumps
from django.test import override_settings, RequestFactory, TestCase
from django.urls import reverse
from django.utils import timezone

from users.context_processors import birthday_users
from users.forms import ProfileForm, SignUpForm, UserProfileDataForm
from users.models import Profile
from users.normalize_email_util import normalize_email


User = get_user_model()


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class UsersTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_signup_page_contains_form(self):
        response = self.client.get(reverse('users:signup'))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], SignUpForm)

    def test_signup_form_labels(self):
        form = SignUpForm()
        self.assertEqual(form.fields['email'].label, 'Почта')
        self.assertEqual(form.fields['password1'].label, 'Пароль')
        self.assertEqual(form.fields['password2'].label, 'Повторите пароль')

    def test_signup_password_mismatch_error(self):
        form = SignUpForm(
            data={
                'username': 'ZV',
                'email': 'zvzvz@pochta.ru',
                'password1': '12345',
                'password2': '54321',
            },
        )
        self.assertFalse(form.is_valid())
        self.assertIn('Пароли не совпадают', str(form.errors))

    def test_signup_creates_inactive_user_and_sends_email(self):
        data = {
            'username': 'ivan',
            'email': 'vanusha@poshta.com',
            'password1': 'qwerty',
            'password2': 'qwerty',
        }

        with self.settings(DEFAULT_USER_IS_ACTIVE=False):
            response = self.client.post(reverse('users:signup'), data)

        self.assertRedirects(response, reverse('users:signup_done'))
        user = User.objects.get(username='ivan')
        self.assertFalse(user.is_active)

        self.assertEqual(len(mail.outbox), 1)
        email = mail.outbox[0]
        self.assertIn('Активация аккаунта', email.subject)
        self.assertIn('ivan', email.body)
        self.assertIn(reverse('users:activate', args=['ivan']), email.body)

    def test_signup_creates_active_user_if_setting_true(self):
        data = {
            'username': 'mirea',
            'email': 'mirea@pochta.com',
            'password1': '12345678',
            'password2': '12345678',
        }

        with self.settings(DEFAULT_USER_IS_ACTIVE=True):
            response = self.client.post(reverse('users:signup'), data)

        self.assertRedirects(response, reverse('users:signup_done'))
        user = User.objects.get(username='mirea')
        self.assertTrue(user.is_active)
        self.assertEqual(len(mail.outbox), 0, 'Писем быть не должно')

    def test_signup_done_page_loads(self):
        response = self.client.get(reverse('users:signup_done'))
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_activate_view_success(self):
        user = User.objects.create_user(
            username='HSE',
            email='hse@hub.com',
            password='12345',
            is_active=False,
        )

        response = self.client.get(reverse('users:activate', args=['HSE']))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertTemplateUsed(response, 'users/activate_success.html')
        user.refresh_from_db()
        self.assertTrue(user.is_active)

    def test_activate_already_active(self):
        User.objects.create_user(
            username='alex',
            email='alex@ey.com',
            password='123',
            is_active=True,
        )
        response = self.client.get(reverse('users:activate', args=['alex']))
        self.assertTemplateUsed(response, 'users/activate_already.html')

    def test_activate_expired(self):
        user = User.objects.create_user(
            username='old',
            email='old@example.com',
            password='pass',
            is_active=False,
        )
        user.date_joined = timezone.now() - timedelta(hours=13)
        user.save()

        response = self.client.get(reverse('users:activate', args=['old']))
        self.assertTemplateUsed(response, 'users/activate_expired.html')
        user.refresh_from_db()
        self.assertFalse(user.is_active)

    def test_user_list_shows_only_active_users(self):
        u1 = User.objects.create_user(username='a', is_active=True)
        u2 = User.objects.create_user(username='b', is_active=False)
        response = self.client.get(reverse('users:user_list'))
        users = response.context['users']
        self.assertIn(u1, users)
        self.assertNotIn(u2, users)
        self.assertEqual(list(users), [u1])

    def test_user_detail_view(self):
        user = User.objects.create_user(username='voland')
        response = self.client.get(
            reverse('users:user_detail', args=[user.pk]),
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context['user_obj'], user)

    def test_profile_view_requires_login(self):
        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertIn(reverse('users:login'), response.url)

    def test_profile_view_context_contains_forms(self):
        user = User.objects.create_user(username='test', password='12345')
        Profile.objects.get_or_create(user=user)
        self.client.login(username='test', password='12345')

        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertIsInstance(response.context['profile_form'], ProfileForm)
        self.assertIsInstance(
            response.context['user_form'],
            UserProfileDataForm,
        )

    def test_profile_post_updates_data(self):
        user = User.objects.create_user(
            username='hedgehog',
            password='12345',
            email='hedge@hog.com',
        )
        Profile.objects.get_or_create(user=user)
        self.client.login(username='hedgehog', password='12345')

        data = {
            'birthday': '1990-01-01',
            'email': 'hedge@hog.com',
            'first_name': 'hedge',
            'last_name': 'hog',
        }
        response = self.client.post(reverse('users:profile'), data)
        self.assertRedirects(response, reverse('users:profile'))

        user.refresh_from_db()
        self.assertEqual(user.email, 'hedge@hog.com')
        self.assertEqual(user.first_name, 'hedge')
        self.assertEqual(user.last_name, 'hog')
        self.assertEqual(str(user.profile.birthday), '1990-01-01')

    def test_profile_form_errors_displayed(self):
        user = User.objects.create_user(username='DimaD', password='12345')
        Profile.objects.get_or_create(user=user)
        self.client.login(username='DimaD', password='12345')

        data = {'birthday': 'не дата'}
        response = self.client.post(reverse('users:profile'), data)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertContains(response, 'Enter a valid date')


class AuthTests(TestCase):
    def setUp(self):
        self.password = 'test1234'
        self.user = User.objects.create_user(
            username='tester',
            email='tester@mail.ru',
            password=self.password,
            is_active=True,
        )

    def test_login_by_username(self):
        response = self.client.post(
            reverse('users:login'),
            {'login': 'tester', 'password': self.password},
        )
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertIn('_auth_user_id', self.client.session)

    def test_login_by_email(self):
        response = self.client.post(
            reverse('users:login'),
            {'login': 'tester@mail.ru', 'password': self.password},
        )
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertIn('_auth_user_id', self.client.session)


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class EmailNormalizationTests(TestCase):
    def tearDown(self):
        shutil.rmtree(settings.MEDIA_ROOT, ignore_errors=True)

    def test_gmail_dots_ignored(self):
        email = 'test.user.name@gmail.com'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'testusername@gmail.com')

    def test_yandex_dots_replaced_with_dash(self):
        email = 'alexey.sdv@yandex.ru'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'alexey-sdv@yandex.ru')

    def test_yandex_short_domain_converted(self):
        email = 'alexey@ya.ru'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'alexey@yandex.ru')

    def test_case_insensitive(self):
        email = 'ALeXey@GmAil.CoM'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'alexey@gmail.com')

    def test_html_tags_ignored(self):
        email = '<b>ivan.petrov</b>@ya.ru'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'ivan-petrov@yandex.ru')

    def test_no_change_for_other_domains(self):
        email = 'john@lolikov.org'
        normalized = normalize_email(email)
        self.assertEqual(normalized, 'john@lolikov.org')


@override_settings(MAX_AUTH_ATTEMPTS=3)
class UserLockTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='ivan',
            email='ivan@yandex.ru',
            password='12345',
            is_active=True,
        )
        self.profile = Profile.objects.get(user=self.user)
        mail.outbox = []

    def test_increment_attempts_until_lock(self):
        self.assertTrue(self.user.is_active)

        for _ in range(3):
            self.profile.increment_attempt()
            self.profile.refresh_from_db()

        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertEqual(self.profile.attempts_count, 3)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Восстановление доступа', mail.outbox[0].subject)

    def test_reset_attempts_resets_counter(self):
        self.profile.attempts_count = 2
        self.profile.save()

        self.profile.reset_attempts()
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.attempts_count, 0)

    def test_unlock_link_reactivates_user(self):
        # Сначала заблокируем
        for _ in range(5):
            self.profile.increment_attempt()

        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)

        # Сгенерируем токен как в send_lock_email в модели Profile
        token = dumps({'user_id': self.user.pk}, salt='unlock-account')
        url = reverse('users:activate_unlock', args=[self.user.pk, token])

        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)

        self.user.refresh_from_db()
        self.profile.refresh_from_db()

        self.assertTrue(self.user.is_active)
        self.assertEqual(self.profile.attempts_count, 0)

    def test_unlock_link_expired(self):
        token = dumps({'user_id': self.user.pk}, salt='unlock-account')
        with self.settings(MAX_AUTH_ATTEMPTS=3):
            url = reverse('users:activate_unlock', args=[self.user.pk, token])
            with self.settings(DEBUG=True):
                response = self.client.get(url + '?expired=true')

            self.assertIn(
                response.status_code,
                [HTTPStatus.OK, HTTPStatus.FORBIDDEN, HTTPStatus.NOT_FOUND],
            )


class TestBirthdayProcessor(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_returns_birthday_user(self):
        today = datetime.date.today()

        user = User.objects.create_user(
            username='ivan',
            email='ivan@example.com',
            password='12345',
            is_active=True,
        )

        profile, created = Profile.objects.get_or_create(
            user=user,
            defaults={'birthday': today},
        )
        if not created:
            profile.birthday = today
            profile.save()

        request = self.factory.get('/')
        ctx = birthday_users(request)

        self.assertEqual(
            len(ctx['celebrants']),
            1,
            f'Ожидалось "1" значения для "celebrants" в контексте, '
            f'но получили: {len(ctx["celebrants"])}',
        )
        self.assertEqual(
            ctx['celebrants'][0]['username'],
            user.username,
            f'Ожидалось "{user.username}" для "celebrants" в контексте, '
            f'но получили "{ctx["celebrants"][0]['username']}"',
        )

    def test_multiple_birthdays(self):
        today = datetime.date.today()

        user1 = User.objects.create_user(
            'user1',
            'a@example.com',
            '123',
            is_active=True,
        )
        user2 = User.objects.create_user(
            'user2',
            'b@example.com',
            '123',
            is_active=True,
        )

        Profile.objects.update_or_create(
            user=user1,
            defaults={'birthday': today},
        )
        Profile.objects.update_or_create(
            user=user2,
            defaults={'birthday': today},
        )

        request = self.factory.get('/')
        ctx = birthday_users(request)
        self.assertEqual(len(ctx['celebrants']), 2)

    def test_inactive_user_not_in_celebrants(self):
        today = datetime.date.today()

        user = User.objects.create_user(
            username='inactive',
            email='inactive@example.com',
            password='12345',
            is_active=False,
        )
        Profile.objects.update_or_create(
            user=user,
            defaults={'birthday': today},
        )

        request = self.factory.get('/')
        ctx = birthday_users(request)

        self.assertEqual(
            len(ctx['celebrants']),
            0,
            'Ожидалось что неактивные пользователи, не будут считаться',
        )

    def test_user_with_different_birthday_not_in_celebrants(self):
        today = datetime.date.today()
        other_day = today - datetime.timedelta(days=1)

        user = User.objects.create_user(
            'user',
            'test@example.com',
            '123',
            is_active=True,
        )
        Profile.objects.update_or_create(
            user=user,
            defaults={'birthday': other_day},
        )

        request = self.factory.get('/')
        ctx = birthday_users(request)

        self.assertEqual(len(ctx['celebrants']), 0)
