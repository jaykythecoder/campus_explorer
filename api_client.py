import requests

URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
    except requests.Timeout:
        raise ConnectionError("The server took too long to respond. Try again later.")
    except requests.RequestException:
        raise ConnectionError("Could not reach the server. Check your internet and try again.")

    try:
        data = response.json()
    except ValueError:
        raise ValueError("The server sent data that could not be read.")

    if not isinstance(data, list):
        raise ValueError("Unexpected data format from the API.")

    return data

if __name__ == "__main__":
    users = fetch_users()
    print(len(users))
    print(users[0]["name"])
