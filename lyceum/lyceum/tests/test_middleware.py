from django.http import HttpResponse
from django.test import override_settings, RequestFactory, TestCase

from lyceum.middleware import ReverseMiddleware


class ReverseMiddlewareTests(TestCase):
    def setUp(self):
        ReverseMiddleware.counter = 0

        self.get_response = lambda request: HttpResponse("Я хочу домой")

    def test_reverse_response(self):
        middleware = ReverseMiddleware(self.get_response)

        reversed_responses = []
        normal_responses = []

        for i in range(1, 101):
            response = middleware(RequestFactory().get("/"))
            text = response.content.decode("utf-8")

            if text == "Я учох йомод":
                reversed_responses.append(i)
            elif text == "Я хочу домой":
                normal_responses.append(i)
            else:
                self.fail(f"Неожиданный ответ на вызове №{i}: {text}")

        self.assertEqual(reversed_responses, list(range(10, 101, 10)))
        self.assertEqual(len(normal_responses), 90)

    @override_settings(ALLOW_REVERSE=False)
    def test_possibility_to_disable_reverse(self):
        middleware = ReverseMiddleware(self.get_response)

        ReverseMiddleware.counter = 9

        response = middleware(None)
        self.assertEqual(response.content.decode("utf-8"), "Я хочу домой")

    def test_reverse_functionality_on_complex_examples(self):
        """Тестируем чисто реверс слов — сложные случаи."""
        middleware = ReverseMiddleware(self.get_response)

        difficult_cases = {
            "Hello, мир!": "Hello, рим!",
            "Чайничek": "Чайничek",
            "  Есть   пробелы  ": "  ьтсЕ   ылеборп  ",
            "—работает?!": "—театобар?!",
        }

        for text, expected in difficult_cases.items():
            reversed_text = middleware.reverse_words(text)
            self.assertEqual(reversed_text, expected)
