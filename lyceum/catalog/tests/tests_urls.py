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
            ('catalog:item-list', HTTPStatus.OK),
            ('catalog:new-items', HTTPStatus.OK),
            ('catalog:friday-items', HTTPStatus.OK),
            ('catalog:unverified-items', HTTPStatus.OK),
            ('catalog:item-detail', HTTPStatus.NOT_FOUND),
        ],
    )
    def test_catalog_endpoints_availability(self, url_name, expected_status):
        if url_name == 'catalog:item-detail':
            url = reverse(url_name, args=[1])
        else:
            url = reverse(url_name)

        response = self.client.get(url)
        self.assertEqual(
            response.status_code,
            expected_status,
            msg=(
                f'Ошибка на {url_name}: хотели {expected_status}'
                + f'прилетело {response.status_code}'
            ),
        )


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
