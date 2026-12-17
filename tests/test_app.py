import os
import unittest
from unittest.mock import Mock, patch

from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_opens(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"FarmWise", response.data)

    def test_project_files_are_not_public(self):
        response = self.client.get("/.env")
        self.assertEqual(response.status_code, 404)

    def test_missing_api_key_returns_clear_error(self):
        with patch.dict(os.environ, {}, clear=True):
            response = self.client.post("/api/diagnose", data={})
        self.assertEqual(response.status_code, 503)
        self.assertIn("OPENAI_API_KEY", response.get_json()["error"])

    @patch("app.OpenAI")
    def test_text_assessment_uses_openai(self, mock_openai):
        fake_response = Mock()
        fake_response.output_text = "Possible problem: fungal disease"
        mock_openai.return_value.responses.create.return_value = fake_response

        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            response = self.client.post(
                "/api/diagnose",
                data={
                    "category": "crop",
                    "name": "Tomato",
                    "symptoms": "brown spots",
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertIn("fungal disease", response.get_json()["answer"])
        mock_openai.return_value.responses.create.assert_called_once()


if __name__ == "__main__":
    unittest.main()
