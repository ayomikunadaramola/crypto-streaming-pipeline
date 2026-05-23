# 🚀 Real-Time Crypto Streaming Pipeline

A production-style real-time crypto data engineering pipeline built with Python, Redpanda (Kafka-compatible), PostgreSQL, Docker, and Streamlit.

This project streams live cryptocurrency market data from the CoinGecko API into a Kafka-compatible event streaming platform (Redpanda), processes the events using a Kafka consumer, stores them in PostgreSQL, and visualizes the results in a real-time Streamlit dashboard.

---

# 📌 Project Overview

This pipeline demonstrates how modern data engineering systems process streaming financial data in real time using event-driven architecture.

The system continuously:
- Fetches live crypto market data
- Publishes events to a streaming platform
- Consumes and processes streaming messages
- Stores processed data in PostgreSQL
- Displays real-time dashboards and analytics

---

# 🏗️ Architecture Diagram

![Architecture Diagram](screenshots/architecture-diagram.png)

---

# ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion & processing |
| Redpanda | Kafka-compatible streaming platform |
| Kafka Producer | Publishes crypto events |
| Kafka Consumer | Consumes and processes events |
| PostgreSQL | Persistent data storage |
| Streamlit | Real-time dashboard visualization |
| Docker & Docker Compose | Container orchestration |
| CoinGecko API | Real-time crypto market data source |
| pgAdmin | PostgreSQL management UI |

---

# 🔄 End-to-End Pipeline Flow

```text
CoinGecko API
      ↓
Python Kafka Producer
      ↓
Redpanda / Kafka Topic
      ↓
Kafka Consumer
      ↓
PostgreSQL Database
      ↓
Streamlit Dashboard
```

---

# 📂 Project Structure

```text
crypto-streaming-pipeline/
│
├── dashboard/
│   └── app.py
│
├── producer/
│   └── crypto_producer.py
│
├── spark/
│   └── crypto_consumer.py
│
├── sql/
│   └── init.sql
│
├── screenshots/
│   ├── architecture-diagram.png
│   ├── dashboard-ui.png
│   ├── kafka-producer-running.png
│   ├── kafka-consumer-running.png
│   ├── docker-services-running.png
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# 🔥 Features

✅ Real-time crypto market streaming  
✅ Event-driven architecture  
✅ Kafka-compatible streaming with Redpanda  
✅ Real-time dashboard visualization  
✅ PostgreSQL persistent storage  
✅ Dockerized microservices architecture  
✅ End-to-end streaming pipeline  
✅ Interactive analytics dashboard  

---

# 📊 Dashboard Preview

## Real-Time Dashboard

![Dashboard](screenshots/dashboard-ui.png)

---

# 🐳 Docker Services

The pipeline is fully containerized using Docker Compose.

### Running Services
- PostgreSQL
- Redpanda
- pgAdmin
- Kafka Producer
- Kafka Consumer
- Streamlit Dashboard

---

# 📸 Screenshots

## Docker Services Running

![Docker Services](screenshots/docker-services-running.png)

---

## Kafka Producer Streaming Events

![Kafka Producer](screenshots/kafka-producer-running.png)

---

## Kafka Consumer Writing to PostgreSQL

![Kafka Consumer](screenshots/kafka-consumer-running.png)

---

# 🛢️ PostgreSQL Schema

Table: `crypto_prices`

| Column | Description |
|---|---|
| id | Primary key |
| symbol | Crypto symbol |
| name | Cryptocurrency name |
| price_usd | Current USD price |
| market_cap | Market capitalization |
| volume_24h | 24-hour trading volume |
| price_change_24h | 24-hour price change |
| event_time | Event timestamp |
| processed_at | Processing timestamp |

---

# 🚀 How to Run the Project

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/crypto-streaming-pipeline.git
cd crypto-streaming-pipeline
```

---

## 2️⃣ Start Docker Services

```bash
docker compose up
```

---

## 3️⃣ Start Producer

```bash
python producer/crypto_producer.py
```

---

## 4️⃣ Start Consumer

```bash
python spark/crypto_consumer.py
```

---

## 5️⃣ Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

# 📈 Sample Use Cases

- Real-time financial analytics
- Streaming ETL pipelines
- Event-driven architectures
- Kafka streaming demonstrations
- Real-time monitoring systems
- Portfolio-ready data engineering projects

---

# 🧠 Key Data Engineering Concepts Demonstrated

- Real-time streaming
- Event-driven systems
- Kafka architecture
- Producer-consumer patterns
- Stream processing
- Data persistence
- Docker orchestration
- Real-time analytics dashboards

---

# 🔐 Future Improvements

- Add Apache Spark Structured Streaming
- Add Airflow orchestration
- Deploy on AWS/GCP
- Add Prometheus & Grafana monitoring
- Add CI/CD pipeline
- Add schema registry
- Add Redis caching
- Add alerting system

---

# 👨‍💻 Author

## Ayomikun Adaramola

Senior Data Engineer

- LinkedIn: https://www.linkedin.com/in/ayomikun-adaramola-/  
- Portfolio: https://ayomikun-adaramola.netlify.app/
- GitHub: https://github.com/ayomikunadaramola  

---

# ⭐ If You Found This Project Useful

Please consider giving this repository a star ⭐

---