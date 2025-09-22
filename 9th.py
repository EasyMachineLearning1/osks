import requests
import json
url = "https://httpbin.org/"

response = requests.options(url)

print("=" * 50)
print("OPTIONS ЗАПРОС")
print("=" * 50)
print(f"URL: {url}")
print(f"Код ответа: {response.status_code}")
print("\nЗАГОЛОВКИ ОТВЕТА:")
for key, value in response.headers.items():
    print(f"{key}: {value}")
print(f"\nТЕЛО ОТВЕТА:\n{response.text}")


params = {"name": "John", "age": 30}

# GET запрос
response = requests.get(url, params=params)

print("=" * 50)
print("GET ЗАПРОС")
print("=" * 50)
print(f"URL: {response.url}")
print(f"Код ответа: {response.status_code}")

print("\nТЕКСТ ЗАПРОСА (параметры):")
print(f"Параметры: {params}")

print("\nЗАГОЛОВКИ ОТВЕТА:")
for key, value in response.headers.items():
    print(f"{key}: {value}")

print(f"\nТЕЛО ОТВЕТА:\n{response.text}")

url = "https://httpbin.org/post"
data = {"username": "testuser", "password": "testpass"}

# POST запрос
response = requests.post(url, json=data)

print("=" * 50)
print("POST ЗАПРОС")
print("=" * 50)
print(f"URL: {url}")
print(f"Код ответа: {response.status_code}")

print("\nТЕКСТ ЗАПРОСА (данные):")
print(f"Данные: {json.dumps(data, indent=2)}")

print("\nЗАГОЛОВКИ ОТВЕТА:")
for key, value in response.headers.items():
    print(f"{key}: {value}")

print(f"\nТЕЛО ОТВЕТА:\n{response.text}")