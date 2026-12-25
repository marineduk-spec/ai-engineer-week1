import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=-33.45&longitude=-70.66&current_weather=true"

try:
    response = requests.get(url, timeout=5)
    print("상태 코드:", response.status_code)
    response.raise_for_status()
    data = response.json()

    weather = data["current_weather"]
    print("산티아고 현재 기온:", weather["temperature"], "°C")
    print("풍속:", weather["windspeed"], "km/h")
except requests.exceptions.RequestException as e:
    print("데이터를 가져오지 못헀어요:", e)
