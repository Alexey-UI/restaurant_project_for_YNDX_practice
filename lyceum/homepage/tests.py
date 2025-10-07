from http import HTTPStatus

from django.http import HttpResponse
from django.test import override_settings, TestCase  # noqa: I101

from lyceum.middleware import ReverseMiddleware


class HomepageURLTests(TestCase):
    def test_homepage_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_coffee_endpoint(self):
        response = self.client.get("/coffee/")
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertEqual(response.content.decode(), "Я чайник")


class ReverseMiddlewareTests(TestCase):
    def setUp(self):
        ReverseMiddleware.counter = 0

        self.get_response = lambda request: HttpResponse("Я хочу домой")

    def test_reverse_response(self):
        middleware = ReverseMiddleware(self.get_response)

        for _ in range(9):
            response = middleware(None)
            self.assertEqual(response.content.decode("utf-8"), "Я хочу домой")

        response = middleware(None)
        self.assertEqual(response.content.decode("utf-8"), "Я учох йомод")

    @override_settings(ALLOW_REVERSE=False)
    def test_possibility_to_disable_reverse(self):
        middleware = ReverseMiddleware(self.get_response)

        ReverseMiddleware.counter = 9

        response = middleware(None)
        self.assertEqual(response.content.decode("utf-8"), "Я хочу домой")
