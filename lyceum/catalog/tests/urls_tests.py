__all__ = [
    'CatalogURLTests',
    'NecessaryWordsValidatorTests',
]

from http import HTTPStatus

from django.forms import ValidationError
from django.test import TestCase
from django.urls import reverse
from parameterized import parameterized

from catalog.validators import ValidateMustContain


class CatalogURLTests(TestCase):
    @parameterized.expand(
        [
            (lambda: reverse('catalog:item-list'), HTTPStatus.OK, None),
            (
                lambda: reverse('catalog:item-detail', args=[1]),
                HTTPStatus.OK,
                None,
            ),
        ],
    )
    def test_catalog_basic_endpoints(
        self,
        url_resolver,
        expected_status_code,
        expected_content,
    ):
        url = url_resolver()
        response = self.client.get(url)
        self.assertEqual(response.status_code, expected_status_code)
        if expected_content is not None:
            self.assertEqual(response.content.decode(), expected_content)


class NecessaryWordsValidatorTests(TestCase):
    def setUp(self):
        self.validator = ValidateMustContain('превосходно', 'роскошно')

        super(NecessaryWordsValidatorTests, self).setUp()

    @parameterized.expand(
        [
            ('бла бал превосходно лежит на полке.',),
            ('6 пар в понедельник это роскошно!',),
        ],
    )
    def test_valid_texts(self, text):
        self.assertIsNone(self.validator(text))

    @parameterized.expand(
        [
            ('тут нет нужных слов',),
            ('суперпревосходно бла бла',),
        ],
    )
    def test_invalid_texts(self, text):
        with self.assertRaises(ValidationError):
            self.validator(text)
