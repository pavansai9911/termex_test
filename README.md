# Dummy Login API

A simple Python FastAPI application designed to test local API connectivity and Cloudflare Tunnel integration.

---

## 🚀 1. Features

This project provides four simple REST API endpoints.

| HTTP Method | Endpoint | Description |
|:---:|:---|:---|
| **GET** | `/api/login` | Test GET API |
| **POST** | `/api/login` | Test POST API |
| **PATCH** | `/api/login` | Test PATCH API |
| **DELETE** | `/api/login` | Test DELETE API |

All four APIs return a successful JSON response along with the current UTC timestamp.

---

## 🛠️ 2. Technologies Used

- **Python 3** – Programming language
- **FastAPI** – Web API framework
- **Uvicorn** – ASGI server

---

## 📁 3. Project Structure

```text
termex_test/
│
├── main.py
├── requirements.txt
├── README.md
│
└── venv/
```

---


## ⚙️ 4. Installation & Setup

Follow these steps to run the application locally.

Step 1: Create Virtual Environment
bash
python3 -m venv venv

Step 2: Activate Virtual Environment
bash
source venv/bin/activate

Step 3: Install Dependencies
bash
pip install -r requirements.txt

Step 4: Start FastAPI Application
bash
python main.py


Application URL:

http://127.0.0.1:8000


---

## 🌐 5. API Documentation

Once the application is running, access the following resources.

Resource	URL
Swagger UI	http://127.0.0.1:8000/docs
ReDoc	http://127.0.0.1:8000/redoc
Health Check	http://127.0.0.1:8000/



---

## 🧪 6. API Testing

Use Swagger UI or Postman to test the following four endpoints.

6.1 GET API

Endpoint:

http
GET /api/login


Expected Message:

GET API executed successfully

6.2 POST API

Endpoint:

http
POST /api/login


Expected Message:

POST API executed successfully

6.3 PATCH API

Endpoint:

http
PATCH /api/login


Expected Message:

PATCH API executed successfully

6.4 DELETE API

Endpoint:

http
DELETE /api/login


Expected Message:

DELETE API executed successfully


---

## 📦 7. Sample API Response

All four endpoints return the following JSON structure.

json
{
    "status": "success",
    "message": "GET API executed successfully",
    "method": "GET",
    "timestamp": "2026-12-22T16:30:00+00:00"
}


Note: The timestamp is dynamically generated in UTC whenever an API is called.


---

## 🎯 8. Project Objective

The primary objective of this project is to:

Develop a simple FastAPI application.
Test all four HTTP methods locally.
Verify successful API responses and timestamps.
Prepare the application for Docker deployment.
Test public API accessibility using Cloudflare Tunnel.



---

## 📋 9. Development Status
Task	Status
FastAPI application created	✅ Completed
GET API implemented	✅ Completed
POST API implemented	✅ Completed
PATCH API implemented	✅ Completed
DELETE API implemented	✅ Completed
Local API testing	⏳ Pending
Docker configuration	⏳ Pending
Cloudflare Tunnel integration	⏳ Pending



---

## 📝 10. Project Information
Property	Details
Project Name	Dummy Login API
Framework	FastAPI
Language	Python
Server	Uvicorn
Purpose	API and Cloudflare Tunnel connectivity testing

End of Documentation