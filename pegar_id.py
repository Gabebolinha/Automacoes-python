import os
import requests
from dotenv import load_dotenv

load_dotenv()                                  # lê o .env
token = os.getenv("TELEGRAM_TOKEN")

url = f"https://api.telegram.org/bot{token}/getUpdates"
dados = requests.get(url, timeout=10).json()

for item in dados["result"]:
    print(item["message"]["chat"]["id"])