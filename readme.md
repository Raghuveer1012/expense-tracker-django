# Expense Tracker API 💰

A Django REST Framework project to manage and track daily expenses and income.

---

## 🚀 Features

* User Authentication (Token-based)
* Add, Update, Delete Expenses
* Track Income
* REST API endpoints
* Scalable backend structure

---

## 🛠️ Tech Stack

* Python
* Django
* Django REST Framework
* SQLite

---

## 📁 Project Structure

expense-tracker-django/
│
├── expense_tracker/
│   ├── expense_tracker/   # settings
│   ├── expenses/          # app
│   └── manage.py
│
├── .gitignore
├── README.md
└── requirements.txt

---

## ⚙️ Setup Instructions

1. Clone the repo:
   git clone https://github.com/Raghuveer1012/expense-tracker-django.git

2. Go inside folder:
   cd expense-tracker-django

3. Create virtual environment:
   python -m venv .venv

4. Activate environment:
   Windows:
   .venv\Scripts\activate

Linux/Mac:
source .venv/bin/activate

5. Install dependencies:
   pip install -r requirements.txt

6. Run migrations:
   python manage.py migrate

7. Start server:
   python manage.py runserver

---

## 🔗 API Endpoints

* /api/expenses/
* /api/income/
* /api/auth/

---

## 📌 Future Improvements

* Add frontend (React)
* Deploy project (Render / AWS)
* Add filtering & analytics

---

## 👨‍💻 Author

Raghuveer
