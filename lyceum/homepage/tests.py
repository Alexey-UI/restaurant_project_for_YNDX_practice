__all__ = ['HomepageURLTests']

from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse
from parameterized import parameterized


class HomepageURLTests(TestCase):
    @parameterized.expand(
        [
            (lambda: reverse('homepage:main'), HTTPStatus.OK, None),
            (
                lambda: reverse('homepage:coffee'),
                HTTPStatus.IM_A_TEAPOT,
                'Я кинйач',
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
