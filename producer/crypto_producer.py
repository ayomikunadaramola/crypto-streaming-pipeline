import json
import time
from datetime import datetime, timezone

import requests
from kafka import KafkaProducer


KAFKA_TOPIC = "crypto_prices"
KAFKA_SERVER = "localhost:19092"

COINGECKO_URL = "https://api.coingecko.com/api/v3/coins/markets"

COINS = "bitcoin,ethereum,solana,cardano,polkadot"


producer = KafkaProducer(
    bootstrap_servers=KAFKA_SERVER,
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)


def fetch_crypto_data():
    params = {
        "vs_currency": "usd",
        "ids": COINS,
        "order": "market_cap_desc",
        "per_page": 5,
        "page": 1,
        "sparkline": "false",
    }

    response = requests.get(COINGECKO_URL, params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def main():
    print("Starting crypto producer...")

    while True:
        try:
            coins = fetch_crypto_data()

            for coin in coins:
                event = {
                    "symbol": coin.get("symbol"),
                    "name": coin.get("name"),
                    "price_usd": coin.get("current_price"),
                    "market_cap": coin.get("market_cap"),
                    "volume_24h": coin.get("total_volume"),
                    "price_change_24h": coin.get("price_change_percentage_24h"),
                    "event_time": datetime.now(timezone.utc).isoformat(),
                }

                producer.send(KAFKA_TOPIC, event)
                print(f"Sent event: {event}")

            producer.flush()
            time.sleep(30)

        except Exception as error:
            print(f"Producer error: {error}")
            time.sleep(10)


if __name__ == "__main__":
    main()