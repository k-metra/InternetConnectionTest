import requests
from requests.exceptions import ConnectionError

def get_url():
    url = input("Enter URL: ")

    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url

    return url

def test_connection():
    while True:
        option = input("Do you want to test your connection? (Y/N) ").strip().upper()
        if option in ['Y', 'N']:
            if option == 'N':
                print("Goodbye!")
                break
            url = get_url()

            try:
                response = requests.get(url, timeout = 20)
                print("Connecting...")

                print(f"Connection to {url} was successful!")
                print(f"Status Code: {response.status_code}")
            except ConnectionError as ex:
                requests.ConnectionError
                print(f'Failed to connect to {url}.')
            except:
                print("Failed to connect with unparsed error.")
        else:
            print("Invalid input, please try again!")
            continue

test_connection()
