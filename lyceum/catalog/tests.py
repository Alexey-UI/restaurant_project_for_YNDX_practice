from django.test import Client, TestCase


class CatalogURLTests(TestCase):
    def test_catalog_list_endpoint(self):
        response = Client().get("/catalog/")
        self.assertEqual(response.status_code, 200)

    def test_catalog_detail_endpoint(self):
        response = Client().get("/catalog/1/")
        self.assertIn(response.status_code, [200, 404])

    def test_catalog_re_endpoint(self):
        response = Client().get("/catalog/re/100/")
        self.assertEqual(response.content.decode(), "100")
