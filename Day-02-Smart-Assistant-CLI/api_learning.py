import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    response.raise_for_status()

    data = response.json()

    post_id = data['id']
    user_id = data['userId']
    title = data["title"]
    body = data['body']

    print("\n---AEGIS API REPORT---")
    print("POST ID:", post_id)
    print("User Id:", user_id)
    print("Title:", title)
    print("Body:", body)

except requests.exceptions.RequestException as error:
    print("API Error:", error)