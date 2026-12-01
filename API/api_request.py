
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

print("Connecting to API...")

try:
    # Send GET request
    response = requests.get(url, timeout=15)

    if response.status_code == 200:
        data = response.json()

        # Save API response in JSON file
        with open("api_response.json", "w") as file:
            json.dump(data, file, indent=4)

        print("API data fetched successfully!")
        print("Status Code:", response.status_code)
        print("Total posts received:", len(data))
        print("Data saved in api_response.json")

    else:
        print("API request failed.")
        print("Status Code:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
