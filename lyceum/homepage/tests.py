__all__ = ['HomepageURLTests']

from http import HTTPStatus

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from parameterized import parameterized

from lyceum.middleware import ReverseMiddleware

User = get_user_model()


class HomepageURLTests(TestCase):
    def setUp(self):
        ReverseMiddleware.counter = 0
        self.user = User.objects.create_user(
            username='arbuz',
            password='arbuz',
            email='arvbuz@buz.com',
        )

    @parameterized.expand(
        [
            (lambda: reverse('homepage:main'), HTTPStatus.OK, None),
            (
                lambda: reverse('homepage:coffee'),
                HTTPStatus.IM_A_TEAPOT,
                'Я чайник',
            ),
        ],
    )
    def test_homepage_endpoints(
        self,
        url_resolver,
        expected_status,
        expected_text,
    ):
        url = url_resolver()

        if 'coffee' in url:
            self.client.force_login(self.user)

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            expected_status,
            msg=f'вернулся неверный статус для {url}',
        )

        if expected_text is not None:
            self.assertEqual(
                response.content.decode(),
                expected_text,
                msg=f'в ответе {url} неверное содержимое',
            )
