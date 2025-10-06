from django.test import TestCase


class CatalogURLTests(TestCase):
    def test_catalog_list_endpoint(self):
        response = self.client.get("/catalog/")
        self.assertEqual(response.status_code, 200)

    def test_catalog_detail_endpoint(self):
        response = self.client.get("/catalog/1/")
        self.assertIn(response.status_code, [200, 404])

    def test_catalog_re_endpoint(self):
        response = self.client.get("/catalog/re/100/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "100")

    def test_catalog_converter_endpoint(self):
        response = self.client.get("/catalog/converter/100/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "100")
