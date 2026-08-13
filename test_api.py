import requests

print("1. El programa comenzó")

url = "https://youtube138.p.rapidapi.com/channel/videos/"

print("2. URL definida")

headers = {
    "Content-Type": "application/json",
    "x-rapidapi-host": "youtube138.p.rapidapi.com",
    "x-rapidapi-key": "TU_API_KEY"
}

print("3. Headers definidos")

data = {
    "id": "UCJ5v_MCY6GNUBTO8-D3XoAg",
    "filter": "videos_latest",
    "cursor": "",
    "hl": "en",
    "gl": "US"
}

print("4. Datos definidos")

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=30
)

print("5. API respondió")
print("Status:", response.status_code)
print("Respuesta:")
print(response.text)