from http import HTTPStatus

from django.test import TestCase


class HomepageURLTests(TestCase):
    def test_homepage_endpoints(self):
        endpoints = [
            {
                "url": "/",
                "expected_status": HTTPStatus.OK,
                "expected_text": None,
            },
            {
                "url": "/coffee/",
                "expected_status": HTTPStatus.IM_A_TEAPOT,
                "expected_text": "Я чайникqwerty чайник3 (чайник) чайник!",
            },
        ]

        for case in endpoints:
            with self.subTest(url=case["url"]):
                response = self.client.get(case["url"])

                self.assertEqual(
                    response.status_code,
                    case["expected_status"],
                    msg=f"вернулся неверный статус для {case['url']}",
                )

                if case["expected_text"] is not None:
                    self.assertEqual(
                        response.content.decode(),
                        case["expected_text"],
                        msg=f"в ответе {case['url']} неверное содержимое",
                    )
