# FastAPI Blog API

A RESTful blog API built with FastAPI. It provides user registration and login,
JWT-based authentication, and CRUD operations for posts. Each post is associated
with its creator, and only the owner can update or delete a post.

## Features

- User registration and login
- Password hashing with Passlib and bcrypt
- JWT bearer-token authentication
- Create, read, update, and delete posts
- Post ownership and authorization checks
- PostgreSQL database integration with SQLAlchemy
- Interactive API documentation with Swagger UI and ReDoc

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- python-jose
- Passlib / bcrypt
- Uvicorn
- pytest

## API Routes

### Authentication

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/login` | Authenticate a user and receive a JWT access token |

### Users

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/users/` | Register a new user |
| `GET` | `/users/{id}` | Retrieve a user by ID |

### Posts

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/posts?Limit=10` | List posts |
| `POST` | `/posts` | Create a new post |
| `GET` | `/posts/{id}` | Retrieve a post by ID |
| `PUT` | `/posts/{id}` | Update a post owned by the authenticated user |
| `DELETE` | `/posts/{id}` | Delete a post owned by the authenticated user |

## Project Structure

```text
FastAPI/
  app/
    routers/
      auth.py
      post.py
      user.py
    database.py
    main.py
    models.py
    oauth.py
    schemas.py
    utils.py
  requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.9 or newer
- PostgreSQL

### 1. Create a PostgreSQL database

Create a database named `fastapi`, or update the database settings in
`FastAPI/app/database.py` and `FastAPI/app/main.py` to match your PostgreSQL
configuration.

### 2. Install dependencies

```bash
cd FastAPI
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure application settings

Before running the API, update the database connection values and the JWT secret
key to values appropriate for your environment:

- Database connection: `FastAPI/app/database.py`
- PostgreSQL connection used during startup: `FastAPI/app/main.py`
- JWT secret key and algorithm: `FastAPI/app/oauth.py`

Do not use the default JWT secret or database credentials in production.

### 4. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Authentication

Register a user with `POST /users/`, then send an OAuth2 password login request
to `POST /login`.

Example login fields:

- `username`: the registered email address
- `password`: the account password

Use the returned access token as a bearer token for protected post endpoints:

```text
Authorization: Bearer <access_token>
```
