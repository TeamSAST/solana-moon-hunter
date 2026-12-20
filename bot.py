import requests
import time
from datetime import datetime

print("SOLANA MOON HUNTER gestartet!")

URL = "https://api.dexscreener.com/token-profiles/latest/v1"

def scan():
    try:
        response = requests.get(URL, timeout=15)
        coins = response.json()

        for coin in coins:
            if coin.get("chainId") == "solana":
                print("Neuer Solana-Token entdeckt!")
                print("Adresse:", coin.get("tokenAddress"))
                print("Zeit:", datetime.now())

    except Exception as e:
        print("Fehler:", e)

while True:
    scan()
    time.sleep(300)
