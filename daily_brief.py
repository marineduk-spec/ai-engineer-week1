import json
import os
import requests
from dotenv import load_dotenv
load_dotenv()
city = os.getenv("CITY_NAME", "Santiago")
def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=-33.45&longitude=-70.66&current_weather=true"
    res = requests.get(url, timeout=5)
    res.raise_for_status()
    return res.json()["current_weather"]
def get_rates():
    url = "https://open.er-api.com/v6/latest/USD"
    res = requests.get(url, timeout=5)
    res.raise_for_status()
    rates = res.json()["rates"]
    return {"CLP": round(rates["CLP"], 1), "KRW": round(rates["KRW"], 1)}
try:
    weather = get_weather()
    rates = get_rates()
    summary = {
        "city": city,
        "temperature_c": weather["temperature"],
        "windspeed_kmh": weather["windspeed"],
        "usd_to_clp": rates["CLP"],
        "usd_to_krw": rates["KRW"]
    }
    print(f"=== {city} 오늘의 브리핑 ===")
    print("기온:", summary["temperature_c"], "°C / 풍속:", summary["windspeed_kmh"], "km/h")
    print("1 USD =", summary["usd_to_clp"], "CLP /", summary["usd_to_krw"], "KRW")
    with open("brief.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print("brief.json 저장 완료")
except requests.exceptions.RequestException as e:
    print("API 호출 중 오류가 발생했어요:", e)