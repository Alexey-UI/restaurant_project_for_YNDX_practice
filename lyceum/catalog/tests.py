from django.test import Client, TestCase


class CatalogURLTests(TestCase):
    def test_catalog_list_endpoint(self):
        response = Client().get("/catalog/")
        self.assertEqual(response.status_code, 200)

    def test_catalog_detail_endpoint(self):
        response = self.client.get("/catalog/1/")
        self.assertIn(response.status_code, [200, 404])
