# Finance Tracker

---

## Overview
Finance Tracker is a backend application designed to help users record and organize their daily expenses, making it easy to track where their money is spent. It provides a clean and efficient REST API . Built with FastAPI, SQLAlchemy, and PostgreSQL, the project follows a scalable and maintainable backend architecture.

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
- Delete an Expense Field by ID.
- Update any Expense Field by ID.
- Categorize expenses with predefined categories (Food, Grocery, Transport, Shopping, Bills, Entertainment, Health, Other)
- View Yearly details with total expenditure.
- View expenses by entering start date and end date.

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
   uvicorn run:app --host 127.0.0.1 --port 8001 --reload
```

5. Open `http://127.0.0.1:8000/docs` in your browser

---

## API Endpoints

| Method | Endpoint                             | Description                                       |
|--------|--------------------------------------|---------------------------------------------------|
| POST   | `/tracker`                           | Add a new expense with category                   |
| GET    | `/tracker`                           | View all expenses                                 |
| GET    | `/summary?month=6&year=2026`         | Get total spent in a month                        |
| GET    | `/monthly_details?month=6&year=2026` | Get date-wise breakdown for a month               |
| DELETE | /tracker/{id}                        | Delete an expense by ID                           |
| PUT    | /tracker/{id}                        | Update an expense by ID ,also updates the category |
| GET    | /yearly_details                      | Get all expenses and total for a year                          |
| GET    | /range                               | Get expenses and total between two dates                        |


---

## Screenshots

> Swagger UI — Interactive API Documentation
>
1.View Details
![Swagger UI](screenshots/display.png)

2.Add Expense
![Swagger UI](screenshots/add_expense.png)

3.Monthly Summary
![Swagger UI](screenshots/monthly_details_with_sum.png)

4.Delete Expense
![Swagger UI](screenshots/delete.png)

5.Update Expense
![Swagger UI](screenshots/update.png)

6.Yearly Summary
![Swagger UI](screenshots/yearly_details_with_sum.png)

7.Expenses by range
![Swagger UI](screenshots/expenses_by_range.png)
    
---

## Future Scope

- Auto-import expenses from apps like Blinkit, Swiggy, and Zomato via API integration
- User authentication with JWT

---

## Author

Ankita Sanyal — [GitHub](https://github.com/sanyalankita12) | [LinkedIn](https://www.linkedin.com/in/ankitasanyal12)

---