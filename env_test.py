import os
from dotenv import load_dotenv

load_dotenv()

city = os.getenv("CITY_NAME")
api_key = os.getenv("API_KEY")

print("도시:", city)
print("불러온키:", api_key)
