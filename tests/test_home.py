import unittest

from app import app


class HomePageTests(unittest.TestCase):
    def test_home_renders_template(self):
        with app.test_client() as client:
            response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"SAIKO Image Studio", response.data)


if __name__ == "__main__":
    unittest.main()
