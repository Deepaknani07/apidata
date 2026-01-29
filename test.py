import requests
import json
BASE_URL = 'http://127.0.0.1:8000/'
ENDPOINT = 'api/'
response1 = requests.get(BASE_URL+ENDPOINT)
print(response1)
print(response1.status_code)
print(response1.json())