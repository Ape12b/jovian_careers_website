"""Flask's test client covers the demo without network or a deployment."""
import unittest

from app import app


class CareerDemoTest(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_mock_jobs_list(self):
        response = self.client.get("/jobs")
        self.assertEqual(response.status_code, 200)
        self.assertEqual([r["id"] for r in response.json], [1, 2, 3, 4])

    def test_details_and_missing_item(self):
        response = self.client.get("/jobs/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["id"], 1)
        missing = self.client.get("/jobs/9000")
        self.assertEqual(missing.status_code, 404)
        self.assertEqual(missing.json, {"error": "Job not found"})

    def test_demo_html_has_no_application_link(self):
        html = self.client.get("/")
        self.assertEqual(html.status_code, 200)
        self.assertIn(b"fictional", html.data)
        self.assertIn(b"/jobs/1", html.data)
        self.assertNotIn(b"mailto:", html.data)

    def test_about_is_accurate(self):
        result = self.client.get("/about")
        self.assertEqual(result.status_code, 200)
        self.assertIn(b"fictional job fixtures", result.data)


if __name__ == "__main__":
    unittest.main()
