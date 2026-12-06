
class AEGISResponseHandler:

    def format_post(self, data):

        if not isinstance(data, dict):
            return "Invalid API data."

        required_fields = ["id", "userId", "title", "body"]

        if not all(field in data for field in required_fields):
            return "Incomplete API response."

        return (
            "\n========== AEGIS REPORT ==========\n"
            f"Post ID: {data['id']}\n"
            f"User ID: {data['userId']}\n"
            f"Title: {data['title']}\n"
            f"Body: {data['body']}\n"
            "================================="
        )


if __name__ == "__main__":

    handler = AEGISResponseHandler()

    sample_data = {
        "id": 1,
        "userId": 1,
        "title": "AEGIS API Integration",
        "body": "AEGIS is learning API engineering."
    }

    print(handler.format_post(sample_data))