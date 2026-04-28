# Kafka Real-Time Data Streaming Pipeline

## Overview

This project demonstrates a real-time data streaming pipeline using Apache Kafka. It simulates continuous data generation and publishing messages to a Kafka topic using a Python producer.

The goal is to understand event-driven architecture and how streaming data flows through Kafka in real-time systems.

---

## How It Works

A Python Kafka producer continuously generates random JSON data and sends it to a Kafka topic named **test-topic** every 2 seconds.

Each message contains:

* Random ID
* Random value

This simulates real-time data streams commonly used in monitoring systems, IoT, and analytics pipelines.

---

## Key Features

* Real-time data generation
* Kafka producer implementation in Python
* JSON message serialization
* Continuous streaming loop
* Event-driven architecture simulation

---

## Tech Stack

* Python
* Apache Kafka
* Kafka-Python library
* JSON

---

## Code Example

```python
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
```

---

## Setup Instructions

1. Start Kafka and Zookeeper (Docker or local setup)
2. Ensure Kafka is running on `localhost:9092`
3. Install dependencies:

```bash
pip install kafka-python
```

4. Run the producer script:

```bash
python producer.py
```

---

## Future Improvements

* Add Kafka consumer to process messages
* Store streaming data into database (PostgreSQL / MongoDB)
* Integrate with Spark Streaming
* Deploy using Docker Compose

---

## Author

Esraa Abdelazeem
