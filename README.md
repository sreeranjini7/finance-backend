# Finance Backend API

I've built a backend REST API for a finance dashboard system built with Flask and MySQL.
Built as part of a backend engineering assessment.

## Tech Stack

- Python 3.13
- Flask
- Flask-SQLAlchemy
- Flasgger (Swagger UI)
- MySQL
- mysql-connector-python

## Setup Instructions

### 1. Install dependencies

pip install flask flask-sqlalchemy flasgger mysql-connector-python

### 2. Set up MySQL (optional for first run)

Open MySQL and run:

CREATE DATABASE finance_db;

### 3. Configure database connection

Use environment variables:

Option 1 (recommended):

DATABASE_URL=mysql+mysqlconnector://root:yourpassword@127.0.0.1/finance_db

Option 2:

DB_USER=username
DB_PASSWORD=yourpassword
DB_HOST=127.0.0.1
DB_NAME=database_name

The env that I have used are below:
DB_USER=root
DB_PASSWORD=admin123
DB_HOST=127.0.0.1
DB_NAME=finance_db

If no database environment variables are set, the app automatically falls back to SQLite:

sqlite:///finance.db

### 4. Run the server

python app.py

Server runs at http://127.0.0.1:5000

Swagger UI is available at:

http://127.0.0.1:5000/apidocs

## Project Architecture

The codebase is split into layers inside `src`:

- `src/db.py` - SQLAlchemy initialization
- `src/models` - database models (`User`, `Record`)
- `src/crud` - database access logic
- `src/controllers` - business logic and validations
- `src/routes` - Flask route registration and HTTP handlers
- `src/swagger_specs.py` - OpenAPI/Swagger specs used by routes
- `index.py` - main application entrypoint
- `app.py` - compatibility entrypoint that also loads the new app factory

## Roles and Access Control

| Role    | View Summary/Trends | View Records | Create/Update/Delete Records | Manage Users |
|---------|--------------------|--------------|-----------------------------|--------------|
| Viewer  | ✅                 | ❌           | ❌                          | ❌           |
| Analyst | ✅                 | ✅           | ❌                          | ❌           |
| Admin   | ✅                 | ✅           | ✅                          | ✅           |

Access control is enforced using a policy check function check_role() that verifies the user's role before every sensitive operation.

## API Endpoints

### Users

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | /users | Create a new user | Admin only |
| GET | /users | Get all users | Open |
| PUT | /users/<id> | Update user role or status | Admin only |

POST /users — Request body:
{
  "user_id": 1,
  "name": "John",
  "role": "analyst"
}

PUT /users/<id> — Request body:
{
  "user_id": 1,
  "status": "inactive"
}

### Records

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | /records | Create a financial record | Admin only |
| GET  | /records  | Get all records with filters and pagination | Admin, Analyst |
| PUT  | /records/<id> | Update a record | Admin only |
| DELETE | /records/<id> | Soft delete a record | Admin only |

POST /records — Request body:
{
  "user_id": 1,
  "amount": 5000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-03",
  "notes": "Monthly salary"
}

GET /records — Query parameters:
/records?type=income
/records?category=salary
/records?date=2026-04-03
/records?page=1&per_page=10

GET /records — Request body:
{
  "user_id": 2
}

### Dashboard

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | /summary | Total income, expenses, balance, category wise totals | Open |
| GET | /recent | Last 5 financial records | Open |
| GET | /trends | Monthly income and expense trends | Open |

GET /summary — Response:
{
  "total_income": 5000.0,
  "total_expense": 2000.0,
  "balance": 3000.0,
  "category_wise": {
    "salary": 5000.0,
    "food": 2000.0
  }
}

GET /trends — Response:
{
  "2026-04": {
    "income": 5000.0,
    "expense": 2000.0
  }
}

## Features

- Role based access control using policy checks
- Financial records with amount, type, category, date and notes
- Dashboard APIs with aggregated data beyond basic CRUD
- Category wise totals and monthly trends
- Soft delete — records are marked as deleted, not permanently removed
- Pagination — records returned 10 per page by default
- Filtering by type, category and date
- Input validation with clear error messages
- Appropriate HTTP status codes throughout

## Assumptions

- user_id is passed in the request body to identify the acting user
- Authentication via tokens was not implemented to keep the scope simple
- SQLAlchemy ORM is used instead of raw SQL for cleaner code
- Date format follows YYYY-MM-DD
- Soft delete was chosen over hard delete because financial records should never be permanently removed in real systems
- A smaller, well structured solution was prioritized over unnecessary complexity

## Tradeoffs

- Chose Flask over Django for simplicity and transparency
- Chose MySQL over MongoDB because financial data is structured and relational
- Chose policy checks over middleware for access control because it is simpler and more readable for a project of this size