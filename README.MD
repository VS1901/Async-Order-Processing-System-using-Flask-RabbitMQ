# Async Order Processing API using Flask, RabbitMQ & SQLite

**Developed by:** Vaishnavi Sawant  
© 2026 Vaishnavi Sawant. All Rights Reserved.

---

# Project Overview

This project demonstrates:

- Producer-Consumer architecture using RabbitMQ
- Flask API development
- Concurrent request handling using Python Threading
- SQLite database integration
- Queue-based asynchronous processing

The application contains:

1. **POST /order**  
   Accepts an item, stores it in the database with `pending` status, and sends the message to RabbitMQ.

2. **Consumer Worker (RabbitMQ Consumer)**  
   Consumes messages from RabbitMQ and updates the item status to `completed`.

3. **GET /process-concurrent**  
   Triggers 5 concurrent requests to an external API using threading and measures execution time.

---

# Technologies Used

- Python 3.x
- Flask
- RabbitMQ
- Erlang
- SQLite3
- Pika
- Requests
- Threading

---

# Versions Used

| Software | Version |
|---|---|
| Erlang | 27.3.4.11 |
| RabbitMQ | 4.3.1 |
| Python | 3.x |

---

# Project Structure

```bash
project-folder/
│
├── app.py
├── consumer.py
├── sqlconnect.py
├── config.py
├── requirements.txt
├── README.md
├── order.db
└── postman_collection.json
```

---

# Database Schema

## Table: items

| Column | Type |
|---|---|
| id | INTEGER (Auto Increment) |
| item | VARCHAR(20) |
| status | VARCHAR(20) |

---

# Features Implemented

## 1. Producer API (`POST /order`)

### Functionality

- Accepts JSON payload
- Inserts item into database with status = `pending`
- Sends message to RabbitMQ queue
- Returns HTTP `202 Accepted`

### Sample Request

```json
{
    "item":"book"
}
```

### Sample Database Entry

| id | item | status |
|---|---|---|
| 1 | book | pending |

---

## 2. Consumer Worker

### Functionality

- Consumes messages from RabbitMQ
- Reads JSON payload
- Updates corresponding database row status to `completed`
- Uses row `id` to avoid issues with duplicate item names

### Sample Database After Processing

| id | item | status |
|---|---|---|
| 1 | book | completed |

---

## 3. Concurrent Processing API (`GET /process-concurrent`)

### Functionality

- Accepts query parameter `delay_value`
- Sends 5 concurrent GET requests to:

```bash
https://httpbin.org/delay/{delay_value}
```

- Measures total execution time using threading

### Example

```bash
GET /process-concurrent?delay_value=2
```

### Sample Response

```json
{
    "time_taken": 2.11
}
```

---

# Important Design Decisions

## Handling Duplicate Item Names

To ensure rows with the same item name are updated correctly:

- Each inserted row's unique `id` is captured using:

```python
cur.lastrowid
```

- The consumer updates rows using:

```python
WHERE id = ?
```

This guarantees only the correct row is updated.

---

# Setup & Installation Guide

## Step 1 — Clone Repository

```bash
git clone <your-gitlab-repo-link>
cd <project-folder>
```

---

## Step 2 — Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

# RabbitMQ Setup

## RabbitMQ Version

```bash
RabbitMQ 4.3.1
```

## Erlang Version

```bash
Erlang 27.3.4.11
```

---

## Start RabbitMQ Server

### Windows

Start RabbitMQ service from Services or run:

```bash
rabbitmq-server
```

### Verify RabbitMQ

Open browser:

```bash
http://localhost:15672
```

Default credentials:

```bash
Username: guest
Password: guest
```

---

# Database Setup

Run the following command once to create the SQLite database and table:

```bash
python sqlconnect.py
```

This creates:

```bash
order.db
```

with the `items` table.

---

# Running the Application

## Step 1 — Start Flask API

```bash
python app.py
```

Flask server runs on:

```bash
http://127.0.0.1:8000
```

---

## Step 2 — Start Consumer Worker

Open another terminal and run:

```bash
python consumer.py
```

Expected output:

```bash
Waiting for the response...
```

---

# API Testing

---

# 1. POST /order

## Endpoint

```bash
POST http://127.0.0.1:8000/order
```

## Headers

```bash
Content-Type: application/json
```

## Body

```json
{
    "item":"book"
}
```

## Expected Response

```json
{
    "message":"item accepted successfully!"
}
```

Status Code:

```bash
202 Accepted
```

---

# 2. GET /process-concurrent

## Endpoint

```bash
GET http://127.0.0.1:8000/process-concurrent?delay_value=2
```

## Expected Response

```json
{
    "time_taken": 2.07
}
```

Status Code:

```bash
200 OK
```

---

# Postman Collection

A Postman collection file has been included:

```bash
postman_collection.json
```

Import it into Postman for easy API testing.

---

# Requirements

Example `requirements.txt`

```txt
Flask
pika
requests
celery
```

---

# Notes

- SQLite is used for simplicity and easy local setup.
- RabbitMQ is used as the message broker.
- Consumer is intentionally independent of Flask/Celery bindings.
- The consumer processes raw JSON payloads, making it language-independent.

---

# Future Improvements

- Docker support
- Retry mechanism for failed consumers
- Logging system
- REST API documentation using Swagger
- PostgreSQL/MySQL integration
- Deployment using Gunicorn + Nginx

---

# Author

**Vaishnavi Sawant**

---

# Copyright

© 2026 Vaishnavi Sawant. All Rights Reserved.

Unauthorized copying or redistribution of this project, via any medium, is strictly prohibited without permission.