
import requests
from config import API_TIMEOUT


class AEGISAPIClient:

    def __init__(self, timeout=API_TIMEOUT):
        self.timeout = timeout

    def get(self, url):

        try:
            response = requests.get(
                url,
                timeout=self.timeout
            )

            # Execute HTTP status validation
            response.raise_for_status()

            data = response.json()

            return {
                "success": True,
                "status_code": response.status_code,
                "data": data
            }

        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Request timed out"
            }

        except requests.exceptions.HTTPError as error:
            return {
                "success": False,
                "error": str(error),
                "status_code": response.status_code
            }

        except ValueError:
            return {
                "success": False,
                "error": "Invalid JSON response"
            }

        except requests.exceptions.RequestException as error:
            return {
                "success": False,
                "error": str(error)
            }


if __name__ == "__main__":

    client = AEGISAPIClient()

    result = client.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    if result["success"]:
        print("AEGIS API CLIENT: SUCCESS")
        print("Status:", result["status_code"])
        print("Title:", result["data"]["title"])
        print("Configured timeout:", client.timeout)

    else:
        print("AEGIS API CLIENT: FAILED")
        print("Error:", result["error"])
