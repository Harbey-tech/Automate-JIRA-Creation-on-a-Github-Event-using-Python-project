import requests
from requests.auth import HTTPBasicAuth
import json

url = "https://harbey2965.atlassian.net/rest/api/3/issue"

API_TOKEN = ""
auth = HTTPBasicAuth("harbey2965@gmail.com", API_TOKEN)

headers = {
  "Accept": "application/json",
  "Content-Type": "application/json"
}

payload = json.dumps({
  "fields": {
    "project": {
      "id": "10000"   # Replace with your actual project ID
    },
    "summary": "Test Issue from API",
    "description": {
      "type": "doc",
      "version": 1,
      "content": [
        {
          "type": "paragraph",
          "content": [
            {
              "type": "text",
              "text": "This issue was created via the Jira REST API."
            }
          ]
        }
      ]
    },
    "issuetype": {
      "id": "10003"  # Replace with your actual issue type ID (e.g. Task, Bug)
    }
  }
})

response = requests.request(
   "POST",
   url,
   headers=headers,
   data=payload,
   auth=auth
)

print(f"Status Code: {response.status_code}")
print(json.dumps(response.json(), indent=4))
