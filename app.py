from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

while True:
    data = {
        "id": random.randint(1, 100),
        "value": random.random()
    }
    producer.send("test-topic", value=data)
    print("Sent:", data)
    time.sleep(2)