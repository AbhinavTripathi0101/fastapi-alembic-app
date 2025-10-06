#  FastAPI + Alembic + PostgreSQL CRUD Application

This project demonstrates a **complete CRUD (Create, Read, Update, Delete)** application built using **FastAPI**, **SQLAlchemy**, **Alembic**, and **PostgreSQL**.  
It provides a clean, modular structure for managing users with fields such as `name`, `email`, `phone_number`, and `address`.

---

## 🏗️ Tech Stack

- **FastAPI** — Web framework for building APIs  
- **SQLAlchemy ORM** — Database modeling and interaction  
- **Alembic** — Database migrations and version control  
- **PostgreSQL** — Relational database  
- **Pydantic** — Data validation and serialization  
- **Uvicorn** — ASGI server for running the FastAPI app  

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/fastapi-crud-app.git
cd fastapi-crud-app

2️⃣ Create a Virtual Environment

python -m venv venv
source venv/bin/activate   # for macOS/Linux
venv\Scripts\activate      # for Windows

3️⃣ Install Dependencies

pip install -r requirements.txt

```
---
🗃️ Database Setup
```bash
1️⃣ Update Database URL
sqlalchemy.url = postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/fastapi_db

2️⃣ Initialize Alembic (only once)
alembic init alembic

3️⃣ Create Migrations
# Initial migration for 'users' table
alembic revision -m "create users table"

# Later migration for new columns
alembic revision -m "add phone_number and address"

4️⃣ Apply Migrations
alembic upgrade head

```
🧠 Running the Application
```bash
uvicorn app.main:app --reload

The API will be live at:
👉 http://127.0.0.1:8000

You can explore the interactive Swagger UI at:
👉 http://127.0.0.1:8000/docs

```
🔍 API Endpoints
| Method   | Endpoint           | Description         |
| -------- | ------------------ | ------------------- |
| `POST`   | `/users`           | Create a new user   |
| `GET`    | `/users`           | Retrieve all users  |
| `GET`    | `/users/{user_id}` | Retrieve user by ID |
| `PUT`    | `/users/{user_id}` | Update user details |
| `DELETE` | `/users/{user_id}` | Delete a user       |

```
🧾 Alembic Command Reference
| Command                         | Purpose                        |
| ------------------------------- | ------------------------------ |
| `alembic init alembic`          | Initialize Alembic environment |
| `alembic revision -m "message"` | Create a new migration file    |
| `alembic upgrade head`          | Apply all pending migrations   |
| `alembic downgrade -1`          | Revert the last migration      |
| `alembic history`               | View migration history         |

```
🧑‍💻 Author

Abhinav Tripathi

