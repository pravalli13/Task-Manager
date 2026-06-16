# Secure Task Management Web Application

A production-ready, minimalist Full-Stack Task Management web application built with Python Flask, a relational SQLite database, and vanilla frontend technologies. Features secure session authentication, custom route authorization guards, and fully responsive CRUD functionalities.

## 🚀 Tech Stack & Architecture
* **Backend:** Python Flask
* **Database:** SQLite (SQLAlchemy ORM)
* **Authentication:** Flask-Login (Secure cookie session management, `scrypt` password hashing)
* **Frontend:** Semantic HTML5, Custom responsive CSS3 (CSS Variables, Grid/Flexbox), Vanilla JavaScript

## 📂 Project Structure
```text
task-manager/
├── app.py           # Core Application Driver & Blueprint Registry
├── models.py        # Relational Database Schemas (User & Task Models)
├── auth.py          # Authentication Routes & Security Controller
├── tasks.py         # Task Lifecycle Core CRUD Controller
├── templates/       # Dynamic Jinja2 UI Views
└── static/          # Modularized Global Styles and Client Scripts