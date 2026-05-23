import json
import time

import psycopg2
from kafka import KafkaConsumer


KAFKA_TOPIC = "crypto_prices"
KAFKA_SERVER = "redpanda:9092"


consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_SERVER,
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="crypto-group",
    value_deserializer=lambda x: json.loads(x.decode("utf-8")),
)


connection = psycopg2.connect(
    host="crypto_postgres",
    database="crypto_db",
    user="crypto_user",
    password="crypto_pass",
    port=5432,
)

cursor = connection.cursor()


insert_query = """
INSERT INTO crypto_prices (
    symbol,
    name,
    price_usd,
    market_cap,
    volume_24h,
    price_change_24h,
    event_time
)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""


print("Starting consumer...")

while True:
    try:
        for message in consumer:
            data = message.value

            cursor.execute(
                insert_query,
                (
                    data["symbol"],
                    data["name"],
                    data["price_usd"],
                    data["market_cap"],
                    data["volume_24h"],
                    data["price_change_24h"],
                    data["event_time"],
                ),
            )

            connection.commit()

            print(f"Inserted into PostgreSQL: {data}")

    except Exception as error:
        print(f"Consumer error: {error}")
        time.sleep(5)