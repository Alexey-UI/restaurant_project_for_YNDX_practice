from http import HTTPStatus

from django.test import TestCase


class CatalogURLTests(TestCase):
    def test_catalog_basic_endpoints(self):
        basic_endpoints = [
            ("/catalog/", HTTPStatus.OK, None),
            ("/catalog/1/", HTTPStatus.OK, None),
            ("/catalog/re/100/", HTTPStatus.OK, "100"),
            ("/catalog/converter/100/", HTTPStatus.OK, "100"),
        ]

        for url, expected_status_code, expected_content in basic_endpoints:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, expected_status_code)
                if expected_content is not None:
                    self.assertEqual(
                        response.content.decode(),
                        expected_content,
                    )

    def test_catalog_difficult_cases(self):
        bad_cases = [
            "0",
            "-0",
            "-100",
            "10.5",
            "1223gh12b12gh12",
            "&13345%45^",
            "6^^4$",
            "$123",
            "%50",
            "^10",
        ]

        for case in bad_cases:
            with self.subTest(case=case):
                response = self.client.get(f"/catalog/converter/{case}/")
                self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)

        normal_cases = ["010", "10010", "01", "1"]

        for case in normal_cases:
            with self.subTest(case=case):

                response = self.client.get(f"/catalog/converter/{case}/")

                if case in ["010", "01"]:
                    self.assertEqual(response.status_code, HTTPStatus.OK)
                    self.assertEqual(response.content.decode(), str(int(case)))
                else:
                    self.assertEqual(response.status_code, HTTPStatus.OK)
                    self.assertEqual(response.content.decode(), case)
