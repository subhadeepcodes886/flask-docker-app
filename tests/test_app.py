"""Automated tests for Flask Docker Control Center (Version 2.0)."""

import unittest

from app import APP_NAME, APP_PORT, APP_VERSION, WELCOME_MESSAGE, create_app


class FlaskControlCenterTestCase(unittest.TestCase):
    """Test suite verifying dashboard rendering, health checks, and API endpoints."""

    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_homepage_returns_200_and_renders_dashboard_sections(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        for expected in (
            APP_NAME,
            WELCOME_MESSAGE,
            "Overview",
            "Health Monitor",
            "API Explorer",
            "System Information",
            "About Project",
        ):
            self.assertIn(expected, html)

    def test_health_endpoint_returns_200_and_v1_compatible_json(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsNotNone(data)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["message"], "Flask app is running")
        self.assertTrue(data["healthy"])
        self.assertEqual(data["version"], APP_VERSION)
        self.assertIn("timestamp", data)
        self.assertEqual(data["checks"]["flask_server"], "pass")
        self.assertEqual(data["checks"]["dashboard_template"], "pass")

    def test_api_status_endpoint(self):
        response = self.client.get("/api/status")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["app_name"], APP_NAME)
        self.assertEqual(data["version"], APP_VERSION)
        self.assertEqual(data["backend"], "Python + Flask")
        self.assertEqual(data["port"], APP_PORT)
        self.assertIn("python_version", data)
        self.assertIn("flask_version", data)
        self.assertIn("timestamp", data)
        self.assertGreaterEqual(data["endpoint_count"], 4)

    def test_api_info_endpoint(self):
        response = self.client.get("/api/info")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("system", data)
        self.assertIn("endpoints", data)
        self.assertIn("project", data)
        self.assertIn("python_version", data["system"])
        self.assertIn("flask_version", data["system"])
        self.assertIn("operating_system", data["system"])
        self.assertEqual(data["system"]["server_port"], APP_PORT)
        paths = {ep["path"] for ep in data["endpoints"]}
        self.assertTrue({"/", "/health", "/api/status", "/api/info"}.issubset(paths))

    def test_static_assets_are_served(self):
        with self.client.get("/static/css/style.css") as css_resp:
            self.assertEqual(css_resp.status_code, 200)
        with self.client.get("/static/js/script.js") as js_resp:
            self.assertEqual(js_resp.status_code, 200)

    def test_unknown_api_endpoint_returns_json_404(self):
        response = self.client.get("/api/does-not-exist")
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertEqual(data["error"], "Endpoint not found")


if __name__ == "__main__":
    unittest.main()
