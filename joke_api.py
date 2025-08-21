import requests

# Joke API URL (returns random jokes)
url = "https://official-joke-api.appspot.com/random_joke"

# Send GET request
response = requests.get(url)

# Check response
if response.status_code == 200:
    joke = response.json()
    print("😂 Here's a joke for you:")
    print(joke["setup"])
    print(joke["punchline"])
else:
    print("Error:", response.status_code)
