# Finance Tracker

---

## Overview
Finance Tracker is a backend application designed to help users record and organize their daily expenses, making it easy to track where their money is spent. It provides a clean and efficient REST API for managing expense records, categories, and spending history. Built with FastAPI, SQLAlchemy, and PostgreSQL, the project follows a scalable and maintainable backend architecture.

**Note**: This project is actively being developed. Future updates will include advanced financial management features such as budgeting, spending analytics, financial insights, reports, and additional tools to provide a more complete personal finance management experience.

---

## Features:
- RESTful API built with FastAPI
- Add a new expense with merchant name and amount (date & time auto-captured in IST)
- View all recorded expenses
- Get total amount spent in a specific month and year
- View detailed date-wise expense breakdown for any month
- PostgreSQL database integration with SQLAlchemy ORM
- Input validation using Pydantic
- Secure credentials management using environment variables
- Interactive API documentation via Swagger UI
---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| **FastAPI** | Backend framework for building REST APIs |
| **PostgreSQL** | Primary relational database |
| **SQLAlchemy** | ORM for database models and queries |
| **Pydantic** | Input validation and schema definition |
| **python-dotenv** | Environment variable management |
| **Uvicorn** | ASGI server to run the FastAPI app |
| **Swagger UI** | Auto-generated interactive API documentation |

---

## How to Run Locally

1. Clone the repository
```bash
   git clone https://github.com/sanyalankita12/finance-tracker.git
   cd finance-tracker
```

2. Install dependencies
```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv
```

3. Create a `.env` file in the root directory
4. Run the app
```bash
   uvicorn main:app --reload
```

5. Open `http://127.0.0.1:8000/docs` in your browser

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tracker` | Add a new expense |
| GET | `/tracker` | View all expenses |
| GET | `/summary?month=6&year=2026` | Get total spent in a month |
| GET | `/monthly_details?month=6&year=2026` | Get date-wise breakdown for a month |

---

## Screenshots

> Swagger UI — Interactive API Documentation
>
1.View Details
![Swagger UI](screenshots/view_details.png)

2.Add Expense
![Swagger UI](screenshots/tracker_add_expense.png)

3.View Total of The selected Month
![Swagger UI](screenshots/summary.png)

4.Monthly Summary
![Swagger UI](screenshots/monthly_details.png)

---

## Future Scope

- Auto-import expenses from apps like Blinkit, Swiggy, and Zomato via API integration
- User authentication with JWT
- Expense categories (food, transport, shopping etc.)
- Weekly and yearly summaries
- Delete and update expense records

---

## Author

Ankita Sanyal — [GitHub](https://github.com/sanyalankita12) | [LinkedIn](www.linkedin.com/in/ankitasanyal12)

---