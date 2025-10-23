__all__ = ['AboutURLTests']
from http import HTTPStatus

from django.test import Client, TestCase


class AboutURLTests(TestCase):
    def test_about_endpoint(self):
        response = Client().get('/')
        self.assertEqual(response.status_code, HTTPStatus.OK)
