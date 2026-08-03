import unittest

from app import create_app


class SiteTestCase(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Doce Momento".encode(), response.data)
        self.assertIn("Content-Security-Policy", response.headers)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_seo_files(self):
        self.assertEqual(self.client.get("/robots.txt").status_code, 200)
        self.assertEqual(self.client.get("/sitemap.xml").status_code, 200)


if __name__ == "__main__":
    unittest.main()
