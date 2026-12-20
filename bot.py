import os
import json
import urllib.request

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def get_data(url):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.loads(response.read())

def send_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = json.dumps({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    urllib.request.urlopen(req, timeout=20)

def main():
    send_message("🚀 SOLANA MOON HUNTER ist gestartet!")

    coins = get_data(
        "https://api.dexscreener.com/token-profiles/latest/v1"
    )

    solana_coins = [
        coin for coin in coins
        if coin.get("chainId") == "solana"
    ]

    message = "🌙 SOLANA MOON HUNTER\n\n"

    for coin in solana_coins[:10]:
        message += (
            "🪙 Neuer Token-Eintrag\n"
            f"Adresse: {coin.get('tokenAddress')}\n"
            f"Link: {coin.get('url', '')}\n\n"
        )

    if not solana_coins:
        message += "Aktuell keine Solana-Token gefunden."

    send_message(message)

if name == "main":
    main()
