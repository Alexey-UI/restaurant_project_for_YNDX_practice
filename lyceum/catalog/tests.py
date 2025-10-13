# import logging

from http import HTTPStatus

from django.test import TestCase


# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
# )


class CatalogURLTests(TestCase):
    def test_catalog_list_endpoint(self):
        response = self.client.get("/catalog/")
        self.assertEqual(response.status_code, 200)

    def test_catalog_detail_endpoint(self):
        response = self.client.get("/catalog/1/")
        self.assertEqual(response.status_code, 200)

    def test_catalog_re_endpoint(self):
        response = self.client.get("/catalog/re/100/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "100")

    def test_catalog_converter_endpoint(self):
        response = self.client.get("/catalog/converter/100/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "100")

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
        normal_cases = ["010", "10010", "01", "1"]
        for case in bad_cases:
            response = self.client.get(f"/catalog/converter/{case}/")
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
        for case in normal_cases:
            response = self.client.get(f"/catalog/converter/{case}/")
            if case in ["010", "01"]:
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.content.decode(), str(int(case)))
            else:
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.content.decode(), case)
