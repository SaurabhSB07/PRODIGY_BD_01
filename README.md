# PRODIGY_BD_01 – User CRUD API (In-Memory Storage)

## 📌 Project Overview
**Task 1** of **Prodigy InfoTech Backend Development Internship (BD Track)**.

REST API implementing **CRUD operations** on **Users** resource using **Django REST Framework** with **in-memory storage** (hashmap).

---

## 🛠️ Tech Stack
- Python 3.x
- Django 5.x
- Django REST Framework 3.x

---

## ✨ Features
- ✅ Full CRUD operations (Create, Read, Update, Delete)
- ✅ UUID-based unique user IDs
- ✅ In-memory storage (no database)
- ✅ Input validation (email, required fields)
- ✅ Proper HTTP status codes
- ✅ Error handling (400 Bad Request, 404 Not Found)

---

## 🔑 User Model
| Field | Type | Required |
|-------|------|----------|
| `id` | UUID | Auto-generated |
| `name` | String | ✅ Yes |
| `email` | Email | ✅ Yes |
| `age` | Integer | ✅ Yes |

---

## 🔗 API Endpoints

| Method | Endpoint | Description | Status Codes |
|--------|----------|-------------|--------------|
| `POST` | `/api/users/` | Create new user | 201, 400 |
| `GET` | `/api/users/` | List all users | 200 |
| `GET` | `/api/users/<id>/` | Get user by ID | 200, 404 |
| `PUT` | `/api/users/<id>/` | Update user | 200, 404 |
| `DELETE` | `/api/users/<id>/` | Delete user | 204, 404 |

---

## ▶️ Quick Start

```bash
# 1. Clone & Navigate
git clone https://github.com/<your-username>/PRODIGY_BD_01.git
cd PRODIGY_BD_01

# 2. Virtual Environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 3. Install Dependencies
pip install django djangorestframework

# 4. Run Server
python manage.py runserver

# 5. Test API
# http://127.0.0.1:8000/api/users/

##📚 Internship Details
Program: Prodigy InfoTech Backend Development Internship

Track: Backend Development (BD)

Task: 01 - CRUD API with In-Memory Storage

