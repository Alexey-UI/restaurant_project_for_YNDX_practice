from http import HTTPStatus
import json

from django.test import Client, TestCase
from django.urls import reverse


class TimezoneViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('set_timezone')

    def test_set_timezone_saves_valid(self):
        response = self.client.post(
            self.url,
            data={'timezone': 'Europe/Moscow'},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(
            self.client.session['django_timezone'],
            'Europe/Moscow',
        )

    def test_set_timezone_invalid_timezone(self):
        response = self.client.post(
            self.url,
            data=json.dumps({'timezone': 'Invalid/Zone'}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, HTTPStatus.BAD_REQUEST)
        self.assertNotIn('django_timezone', self.client.session)

    def test_set_timezone_missing_timezone(self):
        response = self.client.post(
            self.url,
            data=json.dumps({}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, HTTPStatus.BAD_REQUEST)
        self.assertNotIn('django_timezone', self.client.session)
