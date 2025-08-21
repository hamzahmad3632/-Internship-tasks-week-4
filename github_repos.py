import requests

# Replace with your GitHub username and personal access token
username = "hamzaahmad3632"
token = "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"

# GitHub API URL to get repos of the authenticated user
url = "https://api.github.com/user/repos"

# Send GET request with authentication
response = requests.get(url, auth=(username, token))

# Check if request was successful
if response.status_code == 200:
    repos = response.json()
    print("Your Repositories:")
    for repo in repos:
        print("-", repo["name"])
else:
    print("Error:", response.status_code, response.json())
