
import unittest

from response_handler import AEGISResponseHandler


class TestAEGISResponseHandler(unittest.TestCase):

    def setUp(self):
        self.handler = AEGISResponseHandler()

    def test_valid_post(self):

        data = {
            "id": 1,
            "userId": 1,
            "title": "AEGIS Testing",
            "body": "Testing response handler"
        }

        result = self.handler.format_post(data)

        self.assertIn("AEGIS Testing", result)
        self.assertIn("Post ID: 1", result)

    def test_invalid_data(self):

        result = self.handler.format_post("invalid")

        self.assertEqual(result, "Invalid API data.")

    def test_incomplete_data(self):

        result = self.handler.format_post({"id": 1})

        self.assertEqual(result, "Incomplete API response.")


if __name__ == "__main__":
    unittest.main()
