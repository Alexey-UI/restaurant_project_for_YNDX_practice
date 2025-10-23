__all__ = ['ReverseMiddlewareTests']

from django.http import HttpResponse
from django.test import override_settings, RequestFactory, TestCase

from lyceum.middleware import ReverseMiddleware


class ReverseMiddlewareTests(TestCase):
    def setUp(self):
        ReverseMiddleware.counter = 0
        self.get_response = lambda request: HttpResponse('Я хочу домой')
        self.middleware = ReverseMiddleware(self.get_response)
        self.factory = RequestFactory()

    def tearDown(self):
        ReverseMiddleware.counter = 0

    def test_reverse_response(self):

        reversed_responses = []
        normal_responses = []

        for i in range(1, 101):
            with self.subTest(i=i):
                response = self.middleware(self.factory.get('/'))
                text = response.content.decode('utf-8')

                if text == 'Я учох йомод':
                    reversed_responses.append(i)
                elif text == 'Я хочу домой':
                    normal_responses.append(i)
                else:
                    self.fail(f'Неожиданное поведение на вызове {i}: {text}')

        self.assertEqual(
            reversed_responses,
            list(range(10, 101, 10)),
            msg='на каждом 10 должен был быть реверс',
        )
        self.assertEqual(len(normal_responses), 90)

    @override_settings(ALLOW_REVERSE=False)
    def test_reverse_response_disabled(self):
        ReverseMiddleware.counter = 9
        response = self.middleware(self.factory.get('/'))
        self.assertEqual(response.content.decode('utf-8'), 'Я хочу домой')

    def test_reverse_functionality_on_complex_examples(self):
        difficult_cases = {
            'Hello, мир!': 'Hello, рим!',
            'Чайничek': 'Чайничek',
            '  Есть   пробелы  ': '  ьтсЕ   ылеборп  ',
            '—работает?!': '—театобар?!',
        }

        for text, expected in difficult_cases.items():
            with self.subTest():
                reversed_text = self.middleware.reverse_words(text)
                self.assertEqual(
                    reversed_text,
                    expected,
                    msg='текст перевернулся неожидаемо',
                )
