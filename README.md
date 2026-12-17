# 🚀 Product REST API

A RESTful API built with **Python, Django REST Framework, and JWT Authentication**. This project provides CRUD operations for managing products and secure API access using JSON Web Tokens.

## 🛠️ Technologies

- Python
- Django 6.1
- Django REST Framework
- Simple JWT
- SQLite3
- Postman

## ✨ Features

- 🔐 JWT Authentication
- 🔑 Access and Refresh Tokens
- 📦 Product Management
- ➕ Create Products
- 📋 Retrieve All Products
- 🔍 Retrieve a Single Product
- ✏️ Update Products
- 🗑️ Delete Products
- 🛡️ Protected API Endpoints
- ⚙️ Django Admin Panel

## 📁 Project Structure

```text
rest_api_postman/
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── v1/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── db.sqlite3
├── manage.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/rest_api_postman.git
```

### 2. Navigate to the project directory

```bash
cd rest_api_postman
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Server address:

```text
http://127.0.0.1:8000/
```

## 🔐 API Authentication

This project uses JWT authentication to protect API endpoints.

### Obtain Access & Refresh Tokens

**POST**

```http
http://127.0.0.1:8000/api/login/
```

Request Body:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

### Refresh Access Token

**POST**

```http
http://127.0.0.1:8000/api/refresh/
```

Request Body:

```json
{
    "refresh": "your_refresh_token"
}
```

Use the access token in the Authorization header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## 📡 API Endpoints

Base URL:

```text
http://127.0.0.1:8000/api/
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `/login/` | Obtain JWT tokens |
| POST | `/refresh/` | Refresh access token |
| GET | `/products/` | Get all products |
| POST | `/products/` | Create a product |
| GET | `/products/1/` | Get product details |
| PUT | `/products/1/` | Update a product |
| PATCH | `/products/1/` | Partially update a product |
| DELETE | `/products/1/` | Delete a product |

All product endpoints require JWT authentication.

## 📦 Product Model

Each product contains the following fields:

| Field | Type | Description |
|---|---|---|
| id | Integer | Unique product ID |
| title | String | Product title |
| price | Integer | Product price |
| description | Text | Product description |
| created_at | DateTime | Creation timestamp |

### Example JSON

```json
{
    "title": "Laptop",
    "price": 1200,
    "description": "High-performance laptop"
}
```

## 🧪 API Testing

You can test all API endpoints using **Postman**.

1. Start the Django development server.
2. Obtain JWT tokens through the login endpoint.
3. Copy the access token.
4. Add it to the Authorization header.
5. Test CRUD operations for products.

## 👨‍💻 Author

**Ramazan Raimbekov**

Python Backend Developer

- GitHub: [RamazanRaimbekov](https://github.com/RamazanRaimbekov)

---

⭐ If you find this project useful, feel free to star the repository!

**Built with Python ❤️**
