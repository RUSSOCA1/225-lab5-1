import unittest
from app import get_response


class TestApplication(unittest.TestCase):

    def test_homepage(self):
        status, content_type, body = get_response("/")
        self.assertEqual(status, 200)
        self.assertEqual(content_type, "text/html")
        self.assertIn("Christian Russo", body)

    def test_health(self):
        status, content_type, body = get_response("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, "OK")

    def test_not_found(self):
        status, content_type, body = get_response("/invalid")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
