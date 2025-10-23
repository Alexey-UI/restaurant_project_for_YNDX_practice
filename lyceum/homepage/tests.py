__all__ = ['HomepageURLTests']

from http import HTTPStatus

from django.test import TestCase
from parameterized import parameterized


class HomepageURLTests(TestCase):
    @parameterized.expand(
        [
            ('/', HTTPStatus.OK, None),
            ('/coffee/', HTTPStatus.IM_A_TEAPOT, 'Я чайник'),
        ]
    )
    def test_homepage_endpoints(
        self,
        url,
        expected_status,
        expected_text,
    ):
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
