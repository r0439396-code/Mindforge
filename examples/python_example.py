import requests
import json

API_URL = "http://localhost:5000/api"

print("1. Health Check")
response = requests.get(f"{API_URL}/health")
print(json.dumps(response.json(), indent=2))

print("\n2. Chat API")
response = requests.post(f"{API_URL}/chat", json={"message": "Hello MindForge!"})
print(json.dumps(response.json(), indent=2))

print("\n3. Classification API")
response = requests.post(f"{API_URL}/classify", json={"text": "This product is amazing!"})
print(json.dumps(response.json(), indent=2))

print("\n4. Prediction API")
response = requests.post(f"{API_URL}/predict", json={"data": [1, 2, 3, 4, 5]})
print(json.dumps(response.json(), indent=2))

print("\n✅ Examples complete!")