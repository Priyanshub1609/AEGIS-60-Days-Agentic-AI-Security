
import unittest
from unittest.mock import patch, Mock

from api_client import AEGISAPIClient


class TestAEGISAPIClient(unittest.TestCase):

    def setUp(self):
        self.client = AEGISAPIClient()

    @patch("api_client.requests.get")
    def test_successful_request(self, mock_get):

        response = Mock()
        response.status_code = 200
        response.json.return_value = {"id": 1, "title": "Test"}
        mock_get.return_value = response

        result = self.client.get("https://example.com")

        self.assertTrue(result["success"])
        self.assertEqual(result["status_code"], 200)

    @patch("api_client.requests.get")
    def test_http_error(self, mock_get):

        import requests

        response = Mock()
        response.status_code = 404
        response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("404 Not Found")
        )
        mock_get.return_value = response

        result = self.client.get("https://example.com")

        self.assertFalse(result["success"])
        self.assertEqual(result["status_code"], 404)

    @patch("api_client.requests.get")
    def test_timeout(self, mock_get):

        import requests

        mock_get.side_effect = requests.exceptions.Timeout()

        result = self.client.get("https://example.com")

        self.assertFalse(result["success"])
        self.assertEqual(result["error"], "Request timed out")


if __name__ == "__main__":
    unittest.main()
