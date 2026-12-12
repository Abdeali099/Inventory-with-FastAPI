# Inventory with FastAPI

A simple inventory app to learn FastAPI (following Telusko).
FastAPI + PostgreSQL backend, React frontend, with full CRUD for products.

## Tech

- **Backend:** FastAPI, SQLAlchemy, PostgreSQL
- **Frontend:** React

## Run it

**1. Database**: create a PostgreSQL database:

```bash
sudo -u postgres psql -c "CREATE DATABASE inventory_management;"
```

**2. Backend**: runs on http://localhost:8000:

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv

cp .env.example .env   # then put your DB user and password in .env
uvicorn main:app --reload
```

Tables and sample products are created automatically on first start.
API docs: http://localhost:8000/docs

**3. Frontend**: runs on http://localhost:3000:

```bash
cd frontend
npm install
npm start
```

## API

| Method | Endpoint         | Description       |
| ------ | ---------------- | ----------------- |
| GET    | `/products`      | List all products |
| GET    | `/products/{id}` | Get one product   |
| POST   | `/products`      | Add a product     |
| PUT    | `/products/{id}` | Update a product  |
| DELETE | `/products/{id}` | Delete a product  |
